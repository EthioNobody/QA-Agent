# QA Agent

A local-first, LLM-powered QA pipeline that transforms free-text requirements and observed defects into structured, validated QA artifacts.

The system uses a locally running Ollama model (`qwen3:8b`) through the OpenAI-compatible API, Pydantic v2 schemas for validation, and a file-based knowledge repository for persistent QA intelligence.

The project currently supports:

- Requirement Analysis
- Test Case Generation
- Bug Report Generation
- Regression Suite Generation

All outputs are validated before persistence and stored in both execution reports and a reusable knowledge base.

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

Every stage is implemented as an independent agent sharing the same QA knowledge layer.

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
 ├─ 6. generate_regression(bug.model_dump())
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
├── agents/
│   ├── base_agent.py
│   ├── requirement_agent.py
│   ├── testcase_agent.py
│   ├── bug_agent.py
│   └── regression_agent.py
│
├── schemas/
│   ├── requirement.py
│   ├── testcase.py
│   ├── bug.py
│   └── regression.py
│
├── services/
│   ├── ollama_service.py
│   ├── file_service.py
│   ├── json_service.py
│   ├── report_service.py
│   └── repository_service.py
│
├── prompts/
│   ├── qa_rules.txt
│   ├── requirement.txt
│   ├── testcase.txt
│   ├── bug.txt
│   └── regression.txt
│
├── reports/
│
├── knowledge/
│
├── execution/
│
├── orchestrator/
│
├── vector_db/
│
└── tests/
```

---

# Development Environment

The project is currently developed using:

```text
VS Code
OpenCode
Bash Terminal
GitHub
Python 3.13
Ollama
Qwen3:8b
```

Development workflow:

```text
Implement
 ↓

Run locally
 ↓

Validate with Pydantic
 ↓

Save reports
 ↓

Save knowledge
 ↓

Commit
 ↓

Push to GitHub
```

---

# Setup

## Prerequisites

- Python 3.13+
- Ollama
- qwen3:8b model

---

## Install Dependencies

```bash
pip install openai pydantic python-dotenv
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

---

# Shared QA Knowledge Layer

Every agent automatically prepends:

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
```

Changes to `qa_rules.txt` immediately affect all agents.

---

# Data Contracts

All outputs are validated using Pydantic v2.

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

Future RAG systems should consume data from `knowledge/`.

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
logs/
knowledge/releases/
```

---

## 4. No Automated Test Suite

Validation is manual.

Planned future additions:

```text
pytest
CI/CD
GitHub Actions
```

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

Current agents:

```text
RequirementAgent
TestCaseAgent
BugAgent
RegressionAgent
```

Future agents:

```text
KnowledgeAgent
RAGAgent
AutomationAgent
PlaywrightAgent
ExploratoryAgent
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
```

---

## Planned

```text
⬜ Knowledge Search

⬜ Historical Bug Correlation

⬜ ChromaDB

⬜ Vector Search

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
- No vector search is implemented.

The current implementation prioritizes simplicity, visibility, and rapid experimentation over production-grade scalability.