# RAG Architecture

Current RAG pipeline:

```text
Question

↓

Semantic Search

↓

Knowledge Retrieval

↓

Context Assembly

↓

Qwen3

↓

Answer
```

---

# Components

## SemanticSearchAgent

Finds relevant artifacts using embeddings.

---

## KnowledgeRetriever

Enriches artifacts with:

```text
Root Causes

Risk Areas

Modules

Patterns
```

---

## RAGContextService

Builds context for Qwen.

---

## Qwen3

Generates natural-language answers.

---

# Benefits

✅ Historical Awareness

✅ Defect Correlation

✅ Regression Context

✅ Knowledge Reuse