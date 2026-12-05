# AGENTS.md

## What this repo is

Python 3.13 prototype QA pipeline: sends prompts to a local Ollama model (OpenAI-compatible API), validates responses with Pydantic, and writes JSON reports plus a `knowledge/` store. See `README.md` for setup, architecture, schema reference, and troubleshooting, and `current_implementation.md` for the verified implementation snapshot.

- Git repo exists (currently on branch `staging`; remote `origin`). `.gitignore` covers Python caches, `.env`, logs, and `reports/`, but those paths were already committed and stay tracked until removed from the index. `knowledge/` is intentionally not ignored. No CI, lint, typecheck, or formatter config.
- `tests/` is empty; there is no automated test suite.

## Run

Run from the repo root; all prompt/report/knowledge paths are relative.

```powershell
ollama pull qwen3:8b     # first run only
python test_ollama.py    # manual connectivity smoke test, not pytest
python app.py            # full pipeline; currently fails at regression (see below)
```

`app.py` uses literal `requirement` and `bug_data` strings near the top. To exercise one stage with other input:

```powershell
python -c "from agents.requirement_agent import analyze; print(analyze('Requirement text').model_dump_json(indent=2))"
```

Available stage functions: `analyze(text)`, `generate(analysis)`, `create_bug(issue)`, `generate_regression(bug)`. The last one needs a `dict` today: `generate_regression(bug.model_dump())`.

## Dependencies and config gotchas

- Do **not** run `pip install -r requirements.txt`: that file is actually a stale requirement-analysis prompt, not a dependency list. Installed/required packages are `openai`, `pydantic`, `python-dotenv`.
- `config.py` loads `.env` (`OLLAMA_BASE_URL`, `OLLAMA_MODEL`), but nothing imports `settings`. `services/ollama_service.py` and `test_ollama.py` hardcode `http://localhost:11434/v1` and `qwen3:8b`, so changing `.env` has no effect. Edit `services/ollama_service.py` or wire in `settings` first.
- `.env`'s `APP_ENV` and `LOG_LEVEL` are unused; `logs/` is empty.

## Known failures to expect

- **Regression stage is broken:** `app.py` calls `generate_regression(bug)` with a `BugReport`. `BaseAgent.build_prompt` then calls `json.dumps` on it, raising `TypeError: Object of type BugReport is not JSON serializable`. Pass `bug.model_dump()` in `regression_agent`, teach `BaseAgent` to handle Pydantic models, or call `generate_regression(bug.model_dump())` until fixed.
- **Test-case type normalization can create invalid values:** `testcase_agent` applies `.replace("_", " ").title()` to `type`. `error_handling` becomes `Error Handling` (not in the `Literal`), and even valid `API` becomes `Api` (not in the `Literal`). Use an explicit alias map or extend the schema.
- A failed run preserves artifacts from earlier stages. Do not treat partial `reports/` or `knowledge/` files as a complete pipeline run.

## Pipeline structure

- Flow: `app.py` -> `analyze` -> `generate` -> `create_bug` -> `generate_regression`. Four sequential blocking LLM calls; no retries or caching.
- Agents subclass `BaseAgent`; prompts are `prompts/qa_rules.txt` + the agent's prompt file, with literal `{name}` replacement (`str.replace`, not `str.format`). Doubled braces `{{ }}` are sent to the model unchanged.
- `services/json_service.py` extracts the first `{...}` using a greedy DOTALL regex, so prose or multiple JSON objects in a response can break parsing. Parse/validation errors are not retried.
- Responses are validated by strict Pydantic schemas in `schemas/`; `Literal` values must match exactly. `testcase_agent` normalizes `type` and `priority`; bug and regression outputs receive no normalization.
- IDs are assigned in code (`TS-`, `BUG-`, `REG-` + 8 uppercase hex characters), not by the model.
- `save_json` creates parent directories. Timestamped runs go to `reports/{analyses,testcases,bugs,regressions}/`; ID-named copies go to `knowledge/{requirements,testcases,bugs,regressions}/`.
- `execution/`, `orchestrator/`, `vector_db/`, `knowledge/releases/`, and `tests/` are empty placeholders. `services/repository_service.Repository` reads knowledge JSON but is currently unused.
