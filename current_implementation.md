# Current Implementation Guide

This document describes the current implementation of the QA Agent system.

It is intended for developers working on the codebase and should be updated whenever architectural or behavioral changes are introduced.

---

# Current Architecture

The system currently follows a sequential workflow:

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

Each stage produces a structured Pydantic model that is persisted to both:

```text
reports/
knowledge/
```

---

# Agent Overview

## BaseAgent

Location:

```text
agents/base_agent.py
```

Purpose:

Common functionality shared by all agents.

Responsibilities:

- Load shared QA rules
- Load prompt template
- Replace placeholders
- Execute Ollama request
- Extract JSON response

Flow:

```text
build_prompt()
    ↓

ask()
    ↓

extract_json()
    ↓

return parsed object
```

---

## RequirementAgent

Location:

```text
agents/requirement_agent.py
```

Input:

```python
requirement: str
```

Output:

```python
RequirementAnalysis
```

Purpose:

Analyze requirements and identify:

- Ambiguities
- Assumptions
- Missing requirements
- Risks
- Suggested test areas

Example:

```text
Federal admin can create sectors.
```

Output:

```text
RequirementAnalysis
```

---

## TestCaseAgent

Location:

```text
agents/testcase_agent.py
```

Input:

```python
RequirementAnalysis
```

Output:

```python
TestSuite
```

Responsibilities:

Generate:

- Positive tests
- Negative tests
- Boundary tests
- Security tests
- Accessibility tests
- Hierarchy tests
- Concurrency tests
- Data integrity tests

Normalization:

Before validation:

```python
type
priority
```

are normalized.

Example:

```text
data_integrity
```

becomes

```text
Data Integrity
```

---

## BugAgent

Location:

```text
agents/bug_agent.py
```

Input:

```text
Observed issue
```

Output:

```python
BugReport
```

Responsibilities:

- Generate structured defect reports
- Assign bug classification
- Propose root-cause hypotheses
- Identify impacted areas

Bug IDs are generated in application code:

```text
BUG-XXXXXXXX
```

not by the model.

---

## RegressionAgent

Location:

```text
agents/regression_agent.py
```

Input:

```python
BugReport
```

Output:

```python
RegressionSuite
```

Responsibilities:

- Identify risk areas
- Identify affected modules
- Identify related patterns
- Generate regression recommendations

Regression IDs are generated in application code:

```text
REG-XXXXXXXX
```

---

# Prompt System

All agents load:

```text
prompts/qa_rules.txt
```

before their own prompt.

Prompt assembly:

```text
qa_rules.txt
      +
agent_prompt.txt
      +
runtime input
```

Current prompts:

```text
prompts/
├── qa_rules.txt
├── requirement.txt
├── testcase.txt
├── bug.txt
└── regression.txt
```

---

# QA Knowledge Layer

The QA knowledge layer is defined in:

```text
prompts/qa_rules.txt
```

Purpose:

Provide consistent QA thinking across all agents.

Current focus:

```text
Hierarchy Validation
Data Integrity
Concurrency
Security
Accessibility
Business Rules
Regression Thinking
Root Cause Analysis
```

This file is considered the system's shared QA brain.

---

# Current QA Taxonomy

## Test Case Types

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

## Bug Types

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

# Data Models

## RequirementAnalysis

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

```text
suite_id

feature_name

test_cases
```

Generated in code:

```text
TS-XXXXXXXX
```

---

## BugReport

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

Generated in code:

```text
BUG-XXXXXXXX
```

---

## RegressionSuite

```text
regression_id

bug_id

risk_areas

affected_modules

related_bug_patterns

regression_tests
```

Generated in code:

```text
REG-XXXXXXXX
```

---

# Persistence Strategy

## Reports

Execution history.

```text
reports/
├── analyses
├── testcases
├── bugs
└── regressions
```

Files are timestamp based.

Example:

```text
20261204_224500_bug.json
```

---

## Knowledge

Reusable artifacts.

```text
knowledge/
├── requirements
├── testcases
├── bugs
├── regressions
└── releases
```

Files use stable identifiers.

Example:

```text
BUG-B4CB9540.json

TS-E6CC3CD4.json

REG-923ABF21.json
```

Future retrieval systems should consume these files rather than the reports directory.

---

# RepositoryService

Location:

```text
services/repository_service.py
```

Current responsibilities:

- Load bugs
- Load test suites

Future responsibility:

```text
Historical bug lookups
Pattern matching
Regression intelligence
RAG retrieval
```

---

# Ollama Integration

Current model:

```text
qwen3:8b
```

Current endpoint:

```text
http://localhost:11434/v1
```

Communication occurs through:

```text
services/ollama_service.py
```

Current limitation:

```text
config.py exists but is not yet wired into the runtime.
```

---

# Known Technical Debt

## Configuration

Current:

```text
Hardcoded model
Hardcoded endpoint
```

Desired:

```text
 config.py
     ↓
services/ollama_service.py
```

---

## Placeholder Directories

Not yet implemented:

```text
execution/
orchestrator/
vector_db/
tests/
logs/
```

---

## Vector Search

Current:

```text
Plain JSON storage
```

Future:

```text
ChromaDB
```

---

## Knowledge Retrieval

Current:

```text
File loading
```

Future:

```text
Semantic search
```

---

## Automation

Current:

```text
Not implemented
```

Future:

```text
Playwright Planner
Playwright Executor
```

---

# Planned Evolution

Phase 1 (Current)

```text
Requirement Agent
Test Case Agent
Bug Agent
Regression Agent
```

Phase 2

```text
Knowledge Search
Historical Bug Correlation
Regression Intelligence
```

Phase 3

```text
ChromaDB
Vector Search
RAG
```

Phase 4

```text
Automation Planning
Playwright Execution
Exploratory Testing
```

---

# Success Criterion

The project becomes successful when historical QA knowledge can be reused automatically to:

```text
Generate better tests

Generate better bug reports

Recommend regressions

Detect recurring defect patterns

Enable intelligent exploratory testing
```