---
name: python
description: Write, review, and debug Python code — scripts, packages, data pipelines, async code, and tests. Use when the task involves writing or fixing Python, choosing a library, structuring a module, or diagnosing a Python traceback.
metadata:
  domain: programming-language
---

# Python Skill

Specialized knowledge for producing correct, idiomatic Python in this project (3.12,
managed with `uv`, per `pyproject.toml`).

## When to use

- The user asks for a Python script, module, class, or function.
- The user pastes a Python traceback or describes a bug in Python code.
- The task needs a library recommendation (stdlib vs. third-party) or a
  dependency added to `pyproject.toml`.
- Any subagent task whose deliverable is `.py` code or a Jupyter cell.

## How to use this skill

1. Read `instructions.md` in this directory for the coding standards and
   decision rules to apply before writing or editing code.
2. Read `examples.md` for worked patterns (CLI script, async fetch, pytest
   test, dataclass vs. pydantic) to copy the shape of, not the content.
3. Write the code, then self-check it against the "Checklist before
   returning code" section of `instructions.md`.

## Scope

Covers general-purpose Python. For LangGraph/`deepagents`-specific code
(agents, middleware, backends), prefer the `langgraph` skill instead —
use both together when a task is "write a Python tool for a LangGraph
agent".
