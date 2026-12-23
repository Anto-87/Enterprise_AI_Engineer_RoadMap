# Report Writer — Examples

## 1. Saving a report from within an agent run

```python
report = """# Deep Agent Backend Comparison

## Summary
StateBackend is the right default for single-thread scratch work;
FilesystemBackend and StoreBackend both add persistence but differ in
whether that persistence is cross-thread.

## Findings

| Backend | Lives in | Cross-thread | Survives restart |
|---|---|:---:|:---:|
| StateBackend | LangGraph state | No | No |
| FilesystemBackend | Disk (root_dir) | Yes | Yes |
| StoreBackend | LangGraph BaseStore | Yes | Only with a persistent store |

## Sources
- `AGENTS.md` (project architecture notes)
- `02-backends.ipynb` (worked examples for each backend)

## Open questions
- Which store backend (Postgres vs. in-memory) will production use?

---
Generated 2026-12-23 by deep agent (model: openai:gpt-5.5)
"""

write_file("/reports/deepagents-backend-comparison.md", report)
```

## 2. Closing message after saving

> Saved the backend comparison to `/reports/deepagents-backend-comparison.md`.
> Bottom line: use `StateBackend` for ephemeral scratch work, `FilesystemBackend`
> for disk-backed project context, and `StoreBackend` only when memory must
> cross threads.

## 3. Short-answer case where a report is *not* needed

User: "What's the default backend for `create_deep_agent`?"
Agent: "`StateBackend` — files live in LangGraph state and don't persist
past the thread." (No report written; the answer is a single fact.)

## 4. Follow-up update to an existing report

```python
existing = read_file("/reports/deepagents-backend-comparison.md")
updated = (
    "<!-- update 2026-12-24: added StoreBackend persistent-store note -->\n\n"
    + existing
)
write_file("/reports/deepagents-backend-comparison.md", updated)
```
