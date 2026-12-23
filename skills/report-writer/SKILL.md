---
name: report-writer
description: Turn a finished answer or research result into a structured written report (Markdown) — summary, findings, sources, next steps. Use after completing any substantive task, investigation, or research query, whenever the user asks for a report, write-up, or summary document, or when the agent's final answer should be saved as a durable artifact rather than left only in the chat reply.
metadata:
  domain: output-formatting
---

# Report Writer Skill

Specialized workflow for converting a completed answer into a well-formed
report, written to the agent's file system so it persists as a durable
artifact instead of living only in the conversation.

## When to use

- Immediately after finishing a research task, multi-step investigation, or
  any answer built from several subagent results.
- Whenever the user asks for "a report", "a summary", "write this up", or
  similar.
- Any time the final answer is long or structured enough that a reader
  would want to revisit it as a document rather than scroll back through
  chat.

Do **not** use this for a short, single-fact answer ("what's 2+2", "what's
the capital of France") — a report is overhead there.

## How to use this skill

1. Read `instructions.md` for the report structure, formatting rules, and
   the file-naming/saving convention.
2. Read `examples.md` for a worked example report end to end.
3. Write the report to the agent's file system (e.g.
   `write_file("/reports/<slug>.md", content)`) using the structure in
   `instructions.md`, then confirm to the user where it was saved.

## Scope

This skill only formats and saves the write-up. It does not do the
underlying research or coding — pair it with whatever skill produced the
answer (e.g. `python`, `langgraph`, `aws`), and run it as the last step.
