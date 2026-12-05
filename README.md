# QA Agent

A local-first, LLM-powered QA pipeline that turns free-text requirements and defect reports into structured, validated JSON artifacts.

The project uses a locally running [Ollama](https://ollama.com/) model through its OpenAI-compatible API, Pydantic v2 schemas for output contracts, and a file-based `knowledge/` store. It is a prototype: it is intentionally small, synchronous, and easy to inspect.

> **Current status:** the analysis, test-case, and bug stages work. `app.py` does not complete end-to-end because the regression stage passes a Pydantic model into `json.dumps`. See [Known issues](#known-issues) and [`current_implementation.md`](current_implementation.md) for the detailed verified snapshot.

---

## Table of contents

- [How it works](#how-it-works)
- [Repository layout](#repository-layout)
- [Setup](#setup)
- [Configuration](#configuration)
- [Usage](#usage)
- [Data contracts](#data-contracts)
- [Outputs and naming](#outputs-and-naming)
- [Prompt system](#prompt-system)
- [Error handling and reliability](#error-handling-and-reliability)
- [Known issues](#known-issues)
- [Troubleshooting](#troubleshooting)
- [Extending the pipeline](#extending-the-pipeline)
- [Operational notes](#operational-notes)

---

## How it works

`app.py` runs a fixed, sequential pipeline:

```text
app.py
  │
  ├─ 1. requirement (hard-coded string)
  │
  ├─ 2. analyze(requirement)
  │      └─> RequirementAnalysis
  │          ├─> reports/analyses/<timestamp>_analysis.json
  │          └─> knowledge/requirements/REQ-<timestamp>.json
  │
  ├─ 3. generate(analysis)
  │      └─> TestSuite
  │          ├─> reports/testcases/<timestamp>_testcases.json
  │          └─> knowledge/testcases/TS-<8 hex>.json
  │
  ├─ 4. bug_data (hard-coded string)
  │
  ├─ 5. create_bug(bug_data)
  │      └─> BugReport
  │          ├─> reports/bugs/<timestamp>_bug.json
  │          └─> knowledge/bugs/BUG-<8 hex>.json
  │
  └─ 6. generate_regression(bug)
         └─> RegressionSuite
             ├─> reports/regressions/<timestamp>_regression.json
             └─> knowledge/regressions/REG-<8 hex>.json
```

Each stage is one blocking chat-completion call to the model. There is no queue, caching, retry, or concurrency. Every stage validates the model's JSON against a Pydantic schema before saving it.

An agent's prompt is assembled from:

1. `prompts/qa_rules.txt` — shared enterprise-QA instructions.
2. The agent's own prompt file, for example `prompts/testcase.txt`.
3. The runtime input substituted into `{placeholder}` tokens.

The model is asked to return a single JSON object. `services/json_service.py` extracts the first `{...}` block, parses it, and raises on failure. `save_json` then writes the validated output.

---

## Repository layout

| Path | Purpose | State |
| --- | --- | --- |
| `app.py` | End-to-end pipeline and hard-coded example inputs | Working until the regression stage |
| `config.py` | Loads `.env` into a `Settings` object | **Currently unused** |
| `test_ollama.py` | Manual Ollama connectivity smoke test | Working |
| `requirements.txt` | **Not a dependency file** — contains a stale requirement-analysis prompt | Do not install from it |
| `agents/` | Stage wrappers around `BaseAgent` | Working |
| `schemas/` | Pydantic v2 output contracts | Working |
| `services/` | Ollama client, JSON extraction, prompt loading, persistence, knowledge readers | Working |
| `prompts/` | Prompt templates and shared QA rules | Source of truth for model behavior |
| `reports/` | Timestamped run outputs | Generated at runtime |
| `knowledge/` | Stable, ID-named artifacts for later reuse | Generated at runtime |
| `tests/` | Empty | No automated suite |
| `execution/` | Empty placeholder | Not implemented |
| `orchestrator/` | Empty placeholder | Not implemented |
| `vector_db/` | Empty placeholder | Not implemented |
| `logs/` | Empty | Logging is not implemented |

`knowledge/releases/` is also an empty placeholder.

---

## Setup

### Prerequisites

- **Python 3.13** (tested with 3.13.14).
- **Ollama** running locally and the `qwen3:8b` model pulled.
- The pipeline was developed and tested on Windows; commands below use PowerShell.

### Install

```powershell
ollama pull qwen3:8b
python -m pip install openai pydantic python-dotenv
```

Tested package versions: `openai 3.63.0`, `pydantic 2.14.4`.

> `requirements.txt` is **not** a package manifest, even though its name suggests otherwise. It currently contains an old requirement-analysis prompt and should not be passed to `pip`. Install the three packages above explicitly.

### Verify model connectivity

```powershell
python test_ollama.py
```

Expected output includes a response containing `OK`. If this script fails, fix Ollama before debugging the pipeline.

---

## Configuration

`.env` is loaded by `config.py`:

```dotenv
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=qwen3:8b
APP_ENV=development
LOG_LEVEL=INFO
```

Important caveat: **nothing imports `config.settings`.** The actual Ollama client in `services/ollama_service.py` and the smoke test in `test_ollama.py` hard-code both the URL and the model name. Changing `.env` therefore has no effect on the pipeline today.

To change the endpoint or model, either:

- edit `services/ollama_service.py` (and `test_ollama.py` for the smoke test), or
- wire `config.settings` into `ollama_service.py` and use it when constructing the client and request.

`APP_ENV` and `LOG_LEVEL` are unused.

---

## Usage

Always run commands from the repository root. All prompt, report, and knowledge paths are relative.

### Full pipeline

```powershell
python app.py
```

`app.py` does not accept command-line arguments. Edit the `requirement` and `bug_data` string literals near the top of the file to process different inputs.

The pipeline prints each raw model response and each validated result. Because every stage saves immediately, a later failure leaves partial artifacts in `reports/` and `knowledge/`.

### Run one stage

Requirement analysis:

```powershell
python -c "from agents.requirement_agent import analyze; print(analyze('Federal admin can create subsectors under sectors.').model_dump_json(indent=2))"
```

Analysis plus test-case generation:

```powershell
python -c "from agents.requirement_agent import analyze; from agents.testcase_agent import generate; a=analyze('Federal admin can create subsectors under sectors.'); print(generate(a.model_dump()).model_dump_json(indent=2))"
```

Bug report:

```powershell
python -c "from agents.bug_agent import create_bug; print(create_bug('Module: Subsector Management. Active subsector created under an inactive sector.').model_dump_json(indent=2))"
```

Regression suite (workaround for the current serialization bug):

```powershell
python -c "from agents.bug_agent import create_bug; from agents.regression_agent import generate_regression; b=create_bug('Module: Subsector Management. Active subsector created under an inactive sector.'); print(generate_regression(b.model_dump()).model_dump_json(indent=2))"
```

Passing `b.model_dump()` works because `generate_regression` forwards its argument to `BaseAgent`, which can serialize a `dict` but not a Pydantic model.

For longer experiments, create a temporary script that imports the stage functions rather than fighting PowerShell quoting.

---

## Data contracts

All model output is validated with Pydantic v2. Validation is strict: enum-like fields use `Literal`, so casing and spacing must match exactly. Extra fields are ignored by default, but missing required fields and invalid literals fail validation.

### `RequirementAnalysis` — `schemas/requirement.py`

| Field | Type |
| --- | --- |
| `feature_name` | `str` |
| `ambiguities` | `list[str]` |
| `assumptions` | `list[str]` |
| `missing_requirements` | `list[str]` |
| `risks` | `list[{description: str, severity: Severity}]` |
| `suggested_test_areas` | `list[str]` |
| `testability_score` | `int` |
| `overall_risk` | `Severity` |

### `TestSuite` — `schemas/testcase.py`

| Field | Type |
| --- | --- |
| `suite_id` | `Optional[str]`, assigned in code |
| `feature_name` | `str` |
| `test_cases` | `list[TestCase]` |

Each `TestCase` has `id`, `title`, `type`, `priority`, `description`, `preconditions`, `steps`, and `expected_results`.

Allowed `type` values:

```text
Positive, Negative, Boundary, Security, Accessibility, Hierarchy,
Concurrency, Data Persistence, Data Integrity, Business Rule, API, Regression
```

Allowed `priority` values: `Low`, `Medium`, `High`, `Critical`.

`agents/testcase_agent.py` normalizes model output before validation:

- `type`: underscores become spaces, then the string is title-cased.
- `priority`: title-cased.

This normalization has limitations. See [Known issues](#known-issues).

### `BugReport` — `schemas/bug.py`

| Field | Type |
| --- | --- |
| `bug_id` | `Optional[str]`, assigned in code |
| `bug_type` | `Literal` |
| `title`, `module`, `summary` | `str` |
| `severity`, `priority` | `Literal` |
| `preconditions`, `steps_to_reproduce`, `root_cause_hypothesis`, `affected_areas` | `list[str]` |
| `expected_result`, `actual_result` | `str` |

Allowed `bug_type` values:

```text
Validation, Authorization, Hierarchy, Business Rule, Data Integrity,
UI, API, Accessibility, Performance
```

Bug output is **not** normalized before validation.

### `RegressionSuite` — `schemas/regression.py`

| Field | Type |
| --- | --- |
| `regression_id` | `Optional[str]`, assigned in code |
| `bug_id` | `str` |
| `risk_areas`, `affected_modules`, `related_bug_patterns` | `list[str]` |
| `regression_tests` | `list[{title: str, priority: Priority, reason: str}]` |

Regression output is **not** normalized before validation.

### Severity and priority

Both use the same domain: `Low`, `Medium`, `High`, `Critical`.

---

## Outputs and naming

`services/report_service.save_json` creates missing parent directories and writes UTF-8 JSON with two-space indentation.

### Timestamped reports

Run artifacts go to `reports/`:

```text
reports/analyses/<YYYYmmdd_HHMMSS>_analysis.json
reports/testcases/<YYYYmmdd_HHMMSS>_testcases.json
reports/bugs/<YYYYmmdd_HHMMSS>_bug.json
reports/regressions/<YYYYmmdd_HHMMSS>_regression.json
```

### Knowledge artifacts

ID-named copies go to `knowledge/`:

```text
knowledge/requirements/REQ-<YYYYmmdd_HHMMSS>.json
knowledge/testcases/TS-<8 uppercase hex>.json
knowledge/bugs/BUG-<8 uppercase hex>.json
knowledge/regressions/REG-<8 uppercase hex>.json
```

IDs are generated in Python after validation, not by the model. There is no deduplication, cleanup, or retention policy; reruns accumulate files.

`services/repository_service.py` can read all bug or test-suite JSON files from `knowledge/`, but nothing currently calls it. The service also assumes those directories exist.

---

## Prompt system

Prompts live in `prompts/`:

| File | Used by |
| --- | --- |
| `qa_rules.txt` | Every agent (prepended) |
| `requirement.txt` | `RequirementAgent` |
| `testcase.txt` | `TestCaseAgent` |
| `bug.txt` | `BugAgent` |
| `regression.txt` | `RegressionAgent` |

`BaseAgent.build_prompt` performs literal `str.replace("{name}", value)` substitution. It does **not** use `str.format`, Jinja, or any other template engine.

Consequences:

- Only exact `{placeholder}` tokens are replaced.
- Doubled braces such as `{{ ... }}` are sent to the model unchanged; they are not escaped or collapsed.
- Objects and lists are serialized with `json.dumps(..., indent=2)` before substitution.
- Strings are inserted as-is.
- Prompts are loaded relative to the current working directory, so running from another directory raises `FileNotFoundError`.

`qa_rules.txt` defines the shared QA mindset: hierarchy validation, data integrity, cascading status behavior, regression thinking, and allowed bug classifications. Changing it affects every stage.

---

## Error handling and reliability

The pipeline favors transparency over resilience:

- The raw model response is printed before parsing.
- `extract_json` uses a greedy DOTALL regex (`\{.*\}`), which captures from the first `{` to the last `}`. Prose around one object is tolerated; multiple objects or stray braces can produce invalid JSON.
- On invalid JSON, the parser prints the offending text and re-raises.
- On schema mismatch, Pydantic raises a `ValidationError`.
- There are no retries, schema-repair loops, or fallbacks.
- A failed stage stops the pipeline but preserves outputs from earlier stages.
- The Ollama client is created at import time; an unavailable server does not fail until the first request.

This design makes failures obvious, but it also means output quality depends heavily on the model following the prompt exactly.

---

## Known issues

These are verified behaviors in the current code, not hypothetical concerns.

### 1. The regression stage fails with a serialization error

`app.py` calls `generate_regression(bug)` with a `BugReport` instance. `RegressionAgent` forwards it to `BaseAgent`, which runs:

```python
if not isinstance(value, str):
    value = json.dumps(value, indent=2)
```

`json.dumps` cannot serialize a Pydantic model, so step 6 raises:

```text
TypeError: Object of type BugReport is not JSON serializable
```

Fixes:

- In `agents/regression_agent.py`, pass `bug.model_dump()` to `agent.invoke`.
- Or in `BaseAgent`, handle Pydantic models with `model_dump()` before calling `json.dumps`.
- Until fixed, call `generate_regression(bug.model_dump())` from your own scripts.

### 2. Test-case type normalization can create invalid literals

`TestCaseAgent` title-cases the model's `type` value. That only works for values that map cleanly onto the schema:

- `data_persistence` becomes `Data Persistence` — valid.
- `error_handling` becomes `Error Handling` — **not in the `Literal`**, so validation fails.
- `API` becomes `Api` — **not in the `Literal`**, so validation fails even when the model got it right.

Fix by using an explicit alias map instead of `.title()`, for example mapping `"API"` to `"API"` and deciding whether to support `"Error Handling"`. Alternatively, extend the schema's allowed types and update the prompt.

The same care applies to `BugReport`, which has no normalization at all and requires exact `API`, `UI`, `Business Rule`, and similar values.

### 3. `.env` does not configure the client

`config.py` is dead code today. The real URL and model are hard-coded in `services/ollama_service.py` and `test_ollama.py`.

### 4. `requirements.txt` is misleading

Its contents are a prompt template, not package requirements. Installing from it will not set up the project.

### 5. Several directories are placeholders

`execution/`, `orchestrator/`, `vector_db/`, `logs/`, `tests/`, and `knowledge/releases/` contain no implementation. Do not assume orchestration, execution, vector search, logging, or releases exist.

### 6. There is no automated test suite or CI

`tests/` is empty. There is no pytest configuration, lint config, formatter config, type-check config, or CI workflow. Verification is currently manual.

---

## Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `APIConnectionError` or connection refused | Ollama is not running at the hard-coded URL | Start Ollama / `ollama serve`; verify with `python test_ollama.py` |
| Model not found | `qwen3:8b` is not pulled | `ollama pull qwen3:8b` |
| `FileNotFoundError: prompts/...` | Command was run outside the repository root | `Set-Location` to the repo root and rerun |
| `ValueError: No JSON found in response` | Model returned prose or no object | Tighten the prompt, lower temperature, or retry |
| `json.JSONDecodeError` | Model returned malformed or multiple JSON objects | Inspect the printed raw response; simplify the requested schema |
| `ValidationError ... literal_error` | Model emitted a value outside a `Literal` | Normalize with an explicit alias map or extend the schema and prompt |
| `TypeError: Object of type BugReport is not JSON serializable` | Regression stage receives a Pydantic model | Pass `bug.model_dump()`; see [Known issues](#known-issues) |
| `pip install -r requirements.txt` does not install dependencies | `requirements.txt` is actually a prompt | Install `openai`, `pydantic`, and `python-dotenv` explicitly |
| Changing `.env` has no effect | `config.py` is not wired in | Edit `services/ollama_service.py` or wire `settings` |

---

## Extending the pipeline

### Add a new agent stage

1. Add a prompt file under `prompts/`.
2. Add a Pydantic output model under `schemas/`.
3. Subclass `BaseAgent` under `agents/` and set `prompt_file`.
4. Write a wrapper function that calls `invoke`, validates the result, assigns any ID, and returns the model.
5. Call the wrapper from `app.py` and save both a timestamped report and a knowledge artifact.

### Change the model or endpoint

For now, edit `services/ollama_service.py`. For a cleaner setup, import `settings` from `config.py`, use `settings.OLLAMA_BASE_URL` and `settings.OLLAMA_MODEL`, then remove the duplicate hard-coded values in `test_ollama.py`.

### Add or rename an allowed classification

Update all three places consistently:

1. The `Literal` in the relevant schema.
2. The allowed-values list in the prompt.
3. Any normalization or alias mapping in the agent wrapper.

### Make the pipeline testable

Because the only external dependency is `services.ollama_service.ask`, tests can monkeypatch that function and validate the parsing, normalization, validation, and persistence layers without running a model. A useful first suite would cover:

- JSON extraction with prose, code fences, and multiple objects.
- Test-case normalization for `API`, `data_persistence`, and unsupported values.
- Regression serialization with a `BugReport` and with a `dict`.
- Pydantic validation failures for each schema.
- ID generation and file naming.

---

## Operational notes

- This is a local prototype. The Ollama endpoint has no authentication; do not expose port `11434` to untrusted networks.
- Generated JSON is untrusted model output even after schema validation. Review it before using it for real QA decisions.
- `.env` currently contains no secrets, but `python-dotenv` is installed and loaded by `config.py`.
- The knowledge store is plain JSON files. There is no index, vector search, migration, or transaction layer.
- Reports and knowledge artifacts are written directly, not atomically. Do not run multiple pipeline instances concurrently against the same directories if exact output integrity matters.
