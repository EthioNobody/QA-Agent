# Current Implementation

This document describes the currently implemented architecture.

---

# High-Level Architecture

```text
RequirementAgent

TestCaseAgent

BugAgent

RegressionAgent

↓

Knowledge Repository

↓

SearchAgent

SemanticSearchAgent

↓

ExplorerAgent

DashboardService

TrendService

↓

KnowledgeRetriever

↓

RAGAgent

↓

CLI
```

---

# Implemented Agents

## RequirementAgent

Input:

```text
Requirement
```

Output:

```text
RequirementAnalysis
```

---

## TestCaseAgent

Input:

```text
RequirementAnalysis
```

Output:

```text
TestSuite
```

---

## BugAgent

Input:

```text
Observed Defect
```

Output:

```text
BugReport
```

---

## RegressionAgent

Input:

```text
BugReport
```

Output:

```text
RegressionSuite
```

---

## SearchAgent

Provides:

```text
Keyword Search
```

across historical artifacts.

---

## SemanticSearchAgent

Provides:

```text
Embedding-Based Retrieval
```

using:

```text
all-MiniLM-L6-v2
```

---

## ExplorerAgent

Generates:

```text
Representative Bugs

Risk Areas

Root Causes

Affected Modules
```

---

## RAGAgent

Combines:

```text
Semantic Search

Knowledge Retrieval

Qwen3 Synthesis
```

to answer QA questions.

---

# Services

## RepositoryService

Loads:

```text
Requirements

Test Suites

Bugs

Regressions
```

---

## EmbeddingService

Creates embeddings using:

```text
Sentence Transformers
```

---

## KnowledgeRetriever

Converts raw retrieval results into structured QA knowledge.

---

## DashboardService

Provides repository analytics.

---

## TrendService

Provides historical trend analysis.

---

# Persistence

## Knowledge

```text
knowledge/

requirements/

testcases/

bugs/

regressions/
```

---

## Reports

```text
reports/

analyses/

testcases/

bugs/

regressions/
```

---

# Vector Retrieval

Current:

```text
Local VectorRepository
```

Indexed:

```text
Bugs

Test Suites

Regressions
```

Future:

```text
Qdrant
```

---

# Interface

Current:

```text
CLI

FastAPI
```

Future:

```text
Web UI
```