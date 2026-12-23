---
name: langgraph
description: Build and reason about LangGraph and deepagents agents — graphs, state, checkpointers, backends, subagents, and middleware. Use when the task involves create_deep_agent, create_agent, a custom LangGraph graph, agent state, memory/backends, or subagent orchestration.
metadata:
  domain: agent-framework
---

# LangGraph / Deep Agents Skill

Specialized knowledge for this project's agent framework: `langgraph` plus
the `deepagents` library built on top of it (see this folder's `AGENTS.md`
for the project's own architecture notes — read that too, it's the
project-level source of truth; this skill is the general how-to).

## When to use

- Creating or modifying a `create_deep_agent(...)` call.
- Choosing or wiring a backend (`StateBackend`, `FilesystemBackend`,
  `StoreBackend`).
- Adding memory (`memory=[...]`), a checkpointer, or a `store=`.
- Designing subagents for context isolation or parallel work.
- Writing or debugging a raw LangGraph graph (nodes, edges, state schema)
  when `deepagents` is too high-level for the task.
- Diagnosing why state isn't persisting, a thread isn't resuming, or a tool
  isn't visible to the model.

## How to use this skill

1. Read `instructions.md` for the decision rules: which backend, when to
   reach for raw LangGraph vs. `create_deep_agent`, how to structure
   subagents and system prompts.
2. Read `examples.md` for runnable snippets matching this repo's existing
   notebooks (`01-basicdeepagents.ipynb`, `02-backends.ipynb`,
   `03.contextengineering.ipynb`).
3. Cross-check against `AGENTS.md` in the project root for the backend
   comparison table and virtual filesystem notes before inventing a new
   pattern.

## Scope

This skill covers the agent/orchestration layer. For the Python code inside
tool functions, use the `python` skill as well. For infrastructure the agent
calls out to (S3, Lambda, Bedrock), use the `aws` skill.
