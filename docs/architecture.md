# Architecture

## Current System

```text
CLI

↓

RAGAgent

↓

KnowledgeRetriever

↓

SemanticSearchAgent

↓

VectorRepository

↓

EmbeddingService

↓

Knowledge Repository
```

---

# Knowledge Flow

```text
Requirement

↓

RequirementAgent

↓

RequirementAnalysis

↓

Knowledge Store
```

---

```text
Bug

↓

BugAgent

↓

BugReport

↓

Knowledge Store
```

---

```text
Historical Artifacts

↓

Search

↓

Semantic Retrieval

↓

Knowledge Retrieval

↓

RAG

↓

Answer
```

---

# Storage

Current:

```text
JSON Files

VectorRepository
```

Planned:

```text
SQLite

Qdrant
```

---

# Future Architecture

```text
CLI

Web UI

API

↓

QA Assistant

↓

Knowledge Layer

↓

SQLite
+
Qdrant

↓

Historical QA Intelligence
```