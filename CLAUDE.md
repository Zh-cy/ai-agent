# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python-based AI agent with Telegram bot interface, memory/state management, and tool-use capabilities. Built on the Anthropic Claude API with ChromaDB for vector storage and LangChain for agent orchestration.

## Environment Setup

The project uses a Python 3.14 virtual environment at `.venv/`. Activate it before running anything:

```bash
source .venv/bin/activate
```

No `requirements.txt` exists yet — dependencies are installed directly into `.venv/`.

## Intended Architecture

The project is structured as five core modules, all currently empty:

- **`agent.py`** — Core AI agent loop using the Anthropic Claude API; orchestrates tool calls, memory retrieval, and response generation
- **`telegram_bot.py`** — Telegram bot entry point via `python-telegram-bot`; handles commands, message routing, and user sessions
- **`tools.py`** — Tool/function registry for the agent; defines callable tools that the Claude API can invoke
- **`memory.py`** — Persistent memory system, likely using ChromaDB for vector embeddings and SQLAlchemy for structured state
- **`heartbeat.py`** — Background task runner or health-check loop

**`SOUL.md`** is intended to hold agent personality and behavior guidelines read by the agent at runtime.

## Key Dependencies

| Package | Purpose |
|---|---|
| `anthropic` 0.96 | Claude API client (primary LLM) |
| `python-telegram-bot` 22 | Telegram bot framework |
| `chromadb` 1.5 | Vector database for memory/RAG |
| `langchain-core` / `langchain-community` | Agent orchestration utilities |
| `fastapi` + `uvicorn` | Optional HTTP API layer |
| `sqlalchemy` | Relational state persistence |
| `python-dotenv` | `.env` file loading |
