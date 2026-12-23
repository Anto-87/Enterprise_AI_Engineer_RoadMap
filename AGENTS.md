# Deep Agents — Architecture Notes

Reference context for any deep agent invoked in this folder. `deepagents` is a
library built on LangGraph for agents that handle complex, multi-step tasks
(inspired by Claude Code, Deep Research, Manus). It adds planning, a virtual
file system for context management, and the ability to spawn subagents, on
top of a normal LangChain/LangGraph tool-calling agent.

## When to reach for a deep agent vs. a plain agent

Use `create_deep_agent` instead of `langchain.agents.create_agent` when the
task needs one or more of:

- Planning and decomposition across multiple steps
- Context too large for one context window, managed via file tools
- Delegation to subagents for context isolation
- Memory that persists across threads/conversations

## Core building blocks

- **Model** — any LangChain chat model (`ChatGroq`, `"openai:gpt-5.4"`, etc.)
- **Tools** — plain Python functions (e.g. `web_search` using `TavilyClient`)
- **System prompt** — role framing (e.g. `"Act as a researcher"`)
- **Backend** — decides where the agent's virtual filesystem physically lives
- **Store** — optional LangGraph store, required for cross-thread persistence

```python
from deepagents import create_deep_agent

deepagent = create_deep_agent(
    model=llm,
    tools=[web_search],
    system_prompt="Act as a researcher",
)
result = deepagent.invoke({"messages": [{"role": "user", "content": "..."}]})
```

## Virtual filesystem & backends

Every deep agent's file tools (`write_file`, `read_file`, etc.) operate on
virtual paths like `/notes/todo.txt`. The **backend** is the only thing that
changes where that data actually lives — agent code and tool calls stay
identical across all three.

| Backend | Lives in | Cross-thread? | Survives restart? | Real file on disk? |
|---|---|:---:|:---:|:---:|
| `StateBackend` (default) | LangGraph state (RAM) | ❌ | ❌ | ❌ |
| `FilesystemBackend(root_dir=..., virtual_mode=True)` | Real disk, under `root_dir` | ✅ | ✅ | ✅ |
| `StoreBackend(namespace=...)` + a LangGraph store | The store, scoped by namespace | ✅ | only with a persistent store | ❌ |

Notes:
- `StateBackend` files only show up in `result["files"]`; carry that dict
  forward manually (`files=result["files"]`) to keep them across calls on the
  same thread.
- `FilesystemBackend` grants the agent real read/write access — point
  `root_dir` at a scratch directory, never at anything sensitive.
- `StoreBackend` is the only backend that lets one thread write a file and a
  different thread read it back; use `InMemoryStore` for dev, a persistent
  store (e.g. Postgres-backed) to survive process restarts.

## Context engineering

Context engineering = giving the agent the right information and tools, in
the right format, so it can accomplish tasks reliably across long-running
sessions. For a deep agent, context comes from several sources:

- **Startup context** — system prompt, tool definitions, initial instructions
- **Runtime context** — user messages, tool results, files read during the run
- **Persisted context** — anything written to the backend (state, disk, or
  store) that carries forward across turns or threads

The virtual filesystem is deep agents' primary mechanism for managing context
that would otherwise overflow the model's context window: instead of keeping
everything in the message history, the agent offloads it to a file and reads
it back only when needed.

## Files in this folder

- `01-basicdeepagents.ipynb` — minimal deep agent vs. plain agent, with a
  `web_search` tool (Tavily) and Groq model
- `02-backends.ipynb` — `StateBackend`, `FilesystemBackend`, `StoreBackend`
  compared side by side
- `03.contextengineering.ipynb` — context engineering concepts (in progress)
