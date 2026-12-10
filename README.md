# QA Intelligence Platform

A local-first AI-powered QA assistant that transforms requirements, defects, historical knowledge, and regression intelligence into actionable QA insights.

The platform uses local LLMs through Ollama, structured Pydantic schemas, semantic retrieval, and Retrieval-Augmented Generation (RAG) to support end-to-end QA workflows while keeping all data under developer control.

---

# Features

## QA Generation

✅ Requirement Analysis

✅ Test Case Generation

✅ Bug Report Generation

✅ Regression Suite Generation

---

## Knowledge & Intelligence

✅ Knowledge Repository

✅ Historical Artifact Storage

✅ Keyword Search

✅ Semantic Search

✅ Historical Correlation

✅ Knowledge Explorer

✅ Dashboard Analytics

✅ Trend Analysis

✅ RAG Assistant

---

## Interface

✅ CLI Assistant

✅ FastAPI

⬜ Web UI

---

# Quick Start

## Install Dependencies

```bash
pip install openai pydantic typer sentence-transformers
```

## Install Ollama

```bash
ollama pull qwen3:8b
```

## Build Vector Index

```bash
python build_vectors.py
```

## Start Using CLI

```bash
python cli.py --help
```

---

# Example Commands

## Ask the QA Knowledge Base

```bash
python cli.py ask \
"What hierarchy problems have occurred before?"
```

## Search Historical Knowledge

```bash
python cli.py search Hierarchy
```

## Semantic Search

```bash
python cli.py semantic-search \
"status inheritance issue"
```

## Explore Knowledge

```bash
python cli.py explore Hierarchy
```

## Dashboard

```bash
python cli.py dashboard
```

## Trends

```bash
python cli.py trends
```

---

# Architecture

```text
User

↓


CLI Assistant

↓


RAG Agent

↓


Knowledge Retrieval

↓


Vector Search

↓


QA Knowledge Repository
```

See:

```text
GOAL.md

CURRENT_IMPLEMENTATION.md

docs/architecture.md
```

for detailed architecture documentation.

---

# Current Status

Implemented:

```text
Requirement Analysis

Test Design

Bug Analysis

Regression Planning

Knowledge Search

Semantic Retrieval

Knowledge Exploration

Dashboard Analytics

Trend Analysis

RAG Assistant

CLI Assistant

FastAPI
```

Future:

```text
Web UI

SQLite

Qdrant

Playwright Planner

Automation Generation
```

---

# License

Private Development Project