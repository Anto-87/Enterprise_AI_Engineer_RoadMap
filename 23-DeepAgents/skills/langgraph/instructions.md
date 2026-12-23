# LangGraph / Deep Agents — Instructions

## `create_deep_agent` vs. plain `create_agent` vs. raw LangGraph

Use `create_deep_agent` when the task needs one or more of:

- Planning/decomposition across multiple steps.
- Context too large for one window, managed via file tools.
- Delegation to subagents for context isolation.
- Memory that persists across threads.

Use plain `langchain.agents.create_agent` for a single-purpose tool-calling
agent with no planning or subagent needs — it's cheaper to reason about and
has less middleware to configure.

Drop to a raw `StateGraph` only when control flow doesn't fit the
agent-loop shape at all (e.g. a fixed multi-stage pipeline with branching
that isn't "call a tool, see a result, decide again").

## Backend selection

| Need | Backend |
|---|---|
| Scratch files for one run/conversation, nothing to persist | `StateBackend` (default) |
| Read/write real project files already on disk (e.g. `AGENTS.md`) | `FilesystemBackend(root_dir=..., virtual_mode=True)` |
| Memory that must survive across *different* threads/sessions | `StoreBackend(store=..., namespace=...)` |

Rules:
- Always pass `virtual_mode=True` with `FilesystemBackend` and point
  `root_dir` at a scratch or project directory — never at anything
  sensitive, since the agent gets real read/write access there.
- `StateBackend` files only appear in `result["files"]`. To carry them
  across separate `.invoke()` calls on the same thread, pass
  `files=result["files"]` forward explicitly.
- `StoreBackend` is the only backend where one thread can write a file and
  a different thread can read it back. Use `InMemoryStore` for
  demos/dev only; use a persistent store (e.g. Postgres-backed) for
  anything that must survive a process restart.

## Memory vs. backend

`memory=[...]` names which files get loaded into the agent's working memory
at the start of a thread. It reads through whatever `backend=` is
configured — so without a `FilesystemBackend` or a pre-seeded `StoreBackend`,
a named memory file loads nothing unless it's seeded via `files=` on
`invoke()`. Always pair `memory=[...]` with a backend/seeding strategy that
actually makes the named file resolvable; don't just add the name and
assume it works.

## Checkpointers

A checkpointer (e.g. `MemorySaver()`) is what makes `thread_id` meaningful
at all — without one, there's no persisted state to resume. Use a fresh
`thread_id` to force a clean load (e.g. to re-trigger memory loading);
reuse a `thread_id` to continue a conversation.

## System prompts and `AGENTS.md`-style context

Prefer an external, versioned file (like this project's `AGENTS.md`) over a
long inline `system_prompt` string for durable "who you are / how you
behave" context. Load it with `Path(...).read_text()` and either pass it
directly as part of `system_prompt`, or make it a memory file read through a
backend. Keep the inline `system_prompt=` short — role framing and
task-specific instruction, not the whole operating manual.

## Subagents

Use subagents when a task:

- Splits into independent, parallelizable chunks (e.g. "research these 3
  topics").
- Needs context isolation — a subagent's exploration shouldn't bloat the
  parent's context window.

Keep a subagent's system prompt scoped to exactly its slice of the task; do
not hand it the parent's full context unless it needs all of it to do the
job.

## Skills vs. subagents vs. `AGENTS.md`

These three serve different lifetimes of context:

- **`AGENTS.md`** — always-loaded, durable identity/architecture context for
  the whole project.
- **Skills** (this `skills/` directory, loaded via `SkillsMiddleware`) —
  on-demand, progressive-disclosure domain knowledge. The model sees only
  name + description until it reads a skill's `SKILL.md`.
- **Subagents** — a different *agent* with its own context window, for
  isolating or parallelizing work, not for injecting knowledge into the
  current one.

Don't duplicate `AGENTS.md` content into a skill, and don't use a subagent
where a skill would do (a subagent costs a full extra agent loop; a skill
costs one file read).

## Checklist before returning agent code

- [ ] Backend choice matches the actual persistence requirement (see table
      above) — not just copied from the nearest example.
- [ ] If `memory=[...]` is set, the backend or `files=` seeding actually
      makes that path resolvable.
- [ ] `thread_id` usage is deliberate (fresh vs. reused) and explained.
- [ ] `FilesystemBackend.root_dir`, if used, points somewhere safe.
