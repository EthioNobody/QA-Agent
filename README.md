# QA Agent

A local-first, LLM-powered QA pipeline that transforms free-text requirements and observed defects into structured, validated QA artifacts.

The core pipeline uses a locally running Ollama model (`qwen3:8b`) through the OpenAI-compatible API, Pydantic schemas, and a file-based knowledge repository. Additional local utilities provide keyword search, semantic search, knowledge exploration, dashboards, and trend summaries.

The project currently supports:

- Requirement Analysis
- Test Case Generation
- Bug Report Generation
- Knowledge Correlation
- Regression Suite Generation
- Keyword Search
- Semantic Search
- Knowledge Exploration
- Repository Analytics
- Trend Analysis
- Vector-Based Retrieval (prototype)

LLM pipeline artifacts are validated with Pydantic and saved as JSON reports and reusable knowledge files. Search and analytics utilities read those files; semantic search uses a separate, locally generated vector index.

---

# Table of Contents

- Overview
- Architecture
- Repository Structure
- Setup
- Configuration
- Usage
- Data Contracts
- QA Taxonomy
- Shared QA Knowledge Layer
- Knowledge Repository
- Outputs and Persistence
- Prompt System
- Error Handling
- Known Issues
- Troubleshooting
- Extending the System
- Roadmap
- Operational Notes

---

# Overview

The QA Agent is a local-first QA intelligence platform designed to assist software testing workflows.

The system turns:

```text
Requirements
    ↓
Requirement Analysis
    ↓
Test Cases
    ↓
Observed Defects
    ↓
Bug Reports
    ↓
Regression Suites
```

into structured JSON artifacts that can later be reused for:

- Knowledge retrieval
- Historical defect analysis
- Intelligent regression testing
- RAG systems
- Future automation planning

The pipeline stages are independent LLM agents; search and analytics are local utilities over the same file-based knowledge repository.

---

# Architecture

Current execution flow:

```text
Requirement
    ↓

RequirementAgent
    ↓

RequirementAnalysis
    ↓

TestCaseAgent
    ↓

TestSuite
    ↓

BugAgent
    ↓

BugReport
    ↓

KnowledgeAgent
    ↓

Historical Correlation
    ↓

RegressionAgent
    ↓

RegressionSuite
```

---

# End-to-End Pipeline

```text
app.py
 │
 ├─ 1. requirement (hard-coded string)
 │
 ├─ 2. analyze(requirement)
 │    └─> RequirementAnalysis
 │         ├─> reports/analyses/<timestamp>_analysis.json
 │         └─> knowledge/requirements/REQ-<timestamp>.json
 │
 ├─ 3. generate(analysis)
 │    └─> TestSuite
 │         ├─> reports/testcases/<timestamp>_testcases.json
 │         └─> knowledge/testcases/TS-<8 hex>.json
 │
 ├─ 4. bug_data (hard-coded string)
 │
 ├─ 5. create_bug(bug_data)
 │    └─> BugReport
 │         ├─> reports/bugs/<timestamp>_bug.json
 │         └─> knowledge/bugs/BUG-<8 hex>.json
 │
 ├─ 6. find_related_knowledge(bug.model_dump())
 │    └─> KnowledgeInsight
 │
 ├─ 7. generate_regression(bug.model_dump(), knowledge.model_dump())
 │    └─> RegressionSuite
 │         ├─> reports/regressions/<timestamp>_regression.json
 │         └─> knowledge/regressions/REG-<8 hex>.json
 │
 └─ QA PIPELINE COMPLETE
```

---

# Repository Structure

```text
qa-agent/
│
├── agents/                 # LLM pipeline, knowledge, keyword search, and exploration
├── schemas/                # Pydantic contracts for pipeline and utility results
├── services/               # Ollama, persistence, repository, analytics, and embeddings
├── repositories/           # Pickle-backed vector index
├── prompts/                # Agent prompts and shared QA rules
├── knowledge/              # Persistent JSON QA artifacts
├── reports/                # Per-run output (git-ignored)
├── data/vectors/           # Generated semantic-search index
├── app.py                  # End-to-end QA pipeline
├── build_vectors.py        # Build the semantic-search index
└── test_*.py               # Manual smoke/demo scripts, not an automated suite
```

---

# Setup

## Prerequisites

- Python 3.13+
- Ollama
- qwen3:8b model
- For semantic search only: `sentence-transformers` and `numpy`

---

## Install Dependencies

```bash
pip install openai pydantic python-dotenv
```

`requirements.txt` currently contains a prompt, not dependency declarations; do not install it with `pip install -r requirements.txt`.

Install the extra semantic-search dependencies only if you use that feature:

```bash
pip install sentence-transformers numpy
```

---

## Pull Model

```bash
ollama pull qwen3:8b
```

---

## Verify Ollama

```bash
python test_ollama.py
```

Expected response:

```text
OK
```

or any valid model output.

---

# Configuration

Current `.env`

```dotenv
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=qwen3:8b
APP_ENV=development
LOG_LEVEL=INFO
```

Current limitation:

`config.py` loads these values but the pipeline still uses hard-coded values inside:

```text
services/ollama_service.py
test_ollama.py
```

Updating `.env` alone does not change runtime behavior.

---

# Usage

Run the complete pipeline:

```bash
python app.py
```

Current inputs are hard-coded inside:

```python
requirement = ...

bug_data = ...
```

Edit these values to test different scenarios.

Run the utility scripts from the repository root:

```bash
python test_search.py            # keyword search
python test_explorer.py          # related-artifact exploration
python test_dashboard.py         # knowledge summary
python test_trends.py            # aggregate trends
python build_vectors.py          # build the local semantic index
python test_semantic_search.py   # semantic search (after building the index)
python test_semantic_agent.py    # semantic-search response model
```

These `test_*.py` files print results; they do not contain pytest assertions. The `tests/` directory is currently empty.

---

# Shared QA Knowledge Layer

Every LLM agent automatically prepends:

```text
prompts/qa_rules.txt
```

before executing.

This file acts as the centralized QA knowledge layer and defines:

- Testing philosophy
- Hierarchy validation
- Data integrity validation
- Root cause analysis
- Bug classification
- Enterprise QA practices
- Regression thinking

Affected agents:

```text
RequirementAgent
TestCaseAgent
BugAgent
RegressionAgent
KnowledgeAgent
```

Changes to `qa_rules.txt` immediately affect all agents.

---

# Data Contracts

LLM outputs and structured utility responses are validated using Pydantic v2 models. The vector repository exposes score/document tuples internally.

Validation failures stop execution immediately.

---

## RequirementAnalysis

Fields:

```text
feature_name

ambiguities
assumptions
missing_requirements

risks

suggested_test_areas

testability_score

overall_risk
```

---

## TestSuite

Contains:

```text
suite_id

feature_name

test_cases
```

Generated automatically:

```text
TS-XXXXXXXX
```

---

## BugReport

Contains:

```text
bug_id

bug_type

title
module

severity
priority

summary

preconditions
steps_to_reproduce

expected_result
actual_result

root_cause_hypothesis

affected_areas
```

Generated automatically:

```text
BUG-XXXXXXXX
```

---

## RegressionSuite

Contains:

```text
regression_id

bug_id

risk_areas

affected_modules

related_bug_patterns

regression_tests
```

Generated automatically:

```text
REG-XXXXXXXX
```

---

# QA Taxonomy

Supported Test Case Categories:

```text
Positive
Negative
Boundary
Security
Accessibility
Hierarchy
Concurrency
Data Persistence
Data Integrity
Business Rule
API
Regression
```

---

## Hierarchy

Examples:

```text
Parent inactive / child active

Parent inactive / create child

Parent deletion

Status inheritance

Cascading activation

Cascading deactivation
```

---

## Concurrency

Examples:

```text
Simultaneous updates

Simultaneous creations

Race conditions

Conflict handling
```

---

## Data Integrity

Examples:

```text
Duplicate prevention

Referential integrity

Orphan records

Relationship validation
```

---

# Bug Classifications

Supported classifications:

```text
Validation
Authorization
Hierarchy
Business Rule
Data Integrity
UI
API
Accessibility
Performance
```

---

# Knowledge Repository

The project uses two storage areas.

---

## reports/

Execution history.

```text
reports/
├── analyses
├── testcases
├── bugs
└── regressions
```

Each run generates timestamped artifacts.

---

## knowledge/

Persistent QA intelligence.

```text
knowledge/
├── requirements
├── testcases
├── bugs
├── regressions
└── releases
```

Examples:

```text
knowledge/bugs/BUG-B4CB9540.json

knowledge/testcases/TS-E6CC3CD4.json

knowledge/regressions/REG-A1B2C3D4.json
```

Keyword search scans the JSON artifacts in `knowledge/`. The knowledge agent finds related bugs by type and module, and the explorer, dashboard, and trend utilities summarize the same repository.

Semantic search is a separate prototype. `build_vectors.py` encodes bugs, regression suites, and test suites with `all-MiniLM-L6-v2` and stores vectors in `data/vectors/index.pkl`. The model may be downloaded the first time it is used. New or changed artifacts are not automatically synchronized with the existing index; existing artifact IDs are skipped.

---

# Regression Agent

Input:

```text
BugReport
```

Output:

```text
RegressionSuite
```

Capabilities:

- Risk area identification
- Affected module analysis
- Related defect pattern detection
- Regression recommendation
- Hierarchy validation coverage
- Data integrity coverage

Example:

```text
Active Subsector Under Inactive Sector
```

Produces regression coverage for:

```text
Status propagation

Parent-child validation

Referential integrity

Cascade behavior

Duplicate prevention
```

---

# Error Handling

Current design preferences:

```text
Transparency
over
Resilience
```

Features:

- Raw model response printed
- Immediate JSON validation
- Immediate schema validation
- No automatic retries
- No self-healing prompts
- No fallback models

Failed stages preserve previously generated outputs.

---

# Known Issues

## 1. .env Not Fully Wired

Runtime values remain hard-coded inside:

```text
services/ollama_service.py
test_ollama.py
```

---

## 2. Agent Taxonomy Evolves Faster Than Schemas

As QA rules become more detailed, agents may generate:

```text
API
Business Rule
Data Integrity
```

before schemas are updated.

When introducing new categories:

1. Update schema literals
2. Update prompts
3. Update agent normalization

---

## 3. Placeholder Directories

Not yet implemented:

```text
execution/
orchestrator/
vector_db/
tests/
knowledge/releases/
```

---

## 4. No Automated Test Suite

The `test_*.py` files are manual output/demo scripts, not an automated test suite. There are no pytest assertions or CI checks currently configured.

Possible future additions:

```text
pytest
CI/CD
GitHub Actions
```

---

## 5. Semantic Index Is Not Automatically Refreshed

The vector index is a local pickle file, separate from the JSON knowledge repository. Run `build_vectors.py` to populate it. Existing artifact IDs are skipped, so changed artifacts may require removing the generated index before rebuilding.

---

# Troubleshooting

| Problem | Fix |
|----------|------|
| Cannot connect to Ollama | Start Ollama and verify with test_ollama.py |
| Model not found | ollama pull qwen3:8b |
| No JSON found | Tighten prompt instructions |
| JSON parsing error | Review printed raw response |
| ValidationError | Update schema or normalize output |
| FileNotFoundError | Run from repository root |

---

# Extending the System

To add a new agent:

1. Create prompt file.
2. Create schema.
3. Subclass `BaseAgent`.
4. Create wrapper function.
5. Save reports.
6. Save knowledge artifacts.

Current agents and utilities:

```text
RequirementAgent
TestCaseAgent
BugAgent
RegressionAgent
KnowledgeAgent
Keyword search
Semantic search (prototype)
Knowledge explorer
Dashboard and trend analysis
```

Not implemented:

```text
RAG answer generation
AutomationAgent
PlaywrightAgent
```

---

# Roadmap

## Completed

```text
✅ Requirement Analysis

✅ Test Case Generation

✅ Bug Report Generation

✅ Regression Generation

✅ Shared QA Rules

✅ Report Persistence

✅ Knowledge Persistence

✅ Bug Classification

✅ Hierarchy Validation

✅ Historical Bug Correlation

✅ Keyword Search

✅ Knowledge Exploration

✅ Repository Dashboard and Trend Summaries

✅ Prototype Semantic Search
```

---

## Planned

```text
⬜ RAG

⬜ Automation Planning

⬜ Playwright Integration

⬜ Exploratory Testing

⬜ CI/CD

⬜ Automated Tests
```

---

# Operational Notes

The project is intentionally local-first.

Security notes:

- Do not expose Ollama publicly.
- Generated JSON remains model output and should be reviewed.
- Knowledge storage is currently plain JSON files.
- No database is used.
- No authentication is implemented.
- Semantic search uses a local pickle index and Sentence Transformers; it is not backed by ChromaDB or a vector database.
- RAG answer generation and a web/API interface are not implemented.

The current implementation prioritizes simplicity, visibility, and rapid experimentation over production-grade scalability.