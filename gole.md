# Project Goal

Build a local-first, LLM-powered QA assistant that turns free-text requirements and defect descriptions into structured, schema-validated QA artifacts.

## Primary goal

Automate the core QA authoring workflow with a locally running Ollama model:

1. Analyze a requirement for ambiguities, assumptions, missing requirements, and risks.
2. Generate comprehensive test cases from that analysis.
3. Convert a raw defect description into a professional bug report.
4. Generate a regression test suite from the bug report.
5. Persist every result as JSON for reporting and later reuse.

## Success criteria

- Each stage produces valid, predictable JSON that conforms to the Pydantic schemas in `schemas/`.
- The full flow can run locally through `app.py` without relying on cloud APIs.
- Generated artifacts are saved to `reports/` for individual runs and `knowledge/` for reusable QA knowledge.
- Prompts and QA rules are easy to inspect and modify.
- The system stays small and understandable enough to extend with new QA stages.

## Non-goals

- Executing tests against a real application.
- Providing a web UI, REST API, or multi-user service.
- Enterprise orchestration, scheduling, or vector search.
- Production-grade retries, observability, or concurrency.

## Current state

The analysis, test-case, and bug stages work. The end-to-end pipeline is not yet complete: the regression stage currently fails because a Pydantic `BugReport` is passed to `json.dumps`. See `README.md` and `AGENTS.md` for details and workarounds.
