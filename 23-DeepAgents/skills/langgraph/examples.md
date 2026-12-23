# LangGraph / Deep Agents — Examples

## 1. Minimal deep agent with a tool

```python
from deepagents import create_deep_agent

agent = create_deep_agent(
    model="openai:gpt-5.5",
    system_prompt=(
        "You are a research assistant specializing in scientific literature. "
        "Always cite sources. Use subagents for parallel research on different topics."
    ),
)
result = agent.invoke({"messages": [{"role": "user", "content": "What is deepagent?"}]})
```

## 2. Loading `AGENTS.md` as durable context, with a checkpointer

```python
from pathlib import Path
from langgraph.checkpoint.memory import MemorySaver
from deepagents import create_deep_agent

agents_md = Path("AGENTS.md").read_text(encoding="utf-8")

agent = create_deep_agent(
    model="openai:gpt-5.4",
    checkpointer=MemorySaver(),
)
result = agent.invoke(
    {"messages": [{"role": "user", "content": f"Project guide:\n\n{agents_md}\n\nWho are you?"}]},
    config={"configurable": {"thread_id": "default-demo-1"}},
)
```

## 3. `StateBackend` + seeded memory (ephemeral, in-state)

```python
from deepagents import create_deep_agent
from deepagents.backends.utils import create_file_data
from langgraph.checkpoint.memory import MemorySaver

agent = create_deep_agent(
    model="openai:gpt-5.4",
    memory=["AGENTS.md"],
    checkpointer=MemorySaver(),
)
result = agent.invoke(
    {
        "messages": [{"role": "user", "content": "What's in your memory?"}],
        "files": {"AGENTS.md": create_file_data(agents_md)},  # seed since StateBackend has no disk
    },
    config={"configurable": {"thread_id": "default-demo-1"}},
)
```

## 4. `FilesystemBackend` — read real project files from disk

```python
from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend
from langgraph.checkpoint.memory import MemorySaver

fs_agent = create_deep_agent(
    model="openai:gpt-5.4",
    backend=FilesystemBackend(root_dir="projects", virtual_mode=True),
    memory=["AGENTS.md"],  # resolves to projects/AGENTS.md
    checkpointer=MemorySaver(),
)
result = fs_agent.invoke(
    {"messages": [{"role": "user", "content": "What's in your memory?"}]},
    config={"configurable": {"thread_id": "fs-demo-1"}},
)
```

## 5. `StoreBackend` — persistent, cross-thread memory

```python
from deepagents import create_deep_agent
from deepagents.backends.store import StoreBackend
from deepagents.backends.utils import create_file_data
from langgraph.store.memory import InMemoryStore
from langgraph.checkpoint.memory import MemorySaver

store = InMemoryStore()
store.put(("memories",), "AGENTS.md", create_file_data(agents_md))

store_agent = create_deep_agent(
    model="openai:gpt-5.4",
    backend=StoreBackend(store=store, namespace=lambda rt: ("memories",)),
    memory=["AGENTS.md"],
    store=store,
    checkpointer=MemorySaver(),
)
result = store_agent.invoke(
    {"messages": [{"role": "user", "content": "What's in your memory?"}]},
    config={"configurable": {"thread_id": "store-demo-1"}},
)
```

## 6. Wiring this project's `skills/` directory into an agent

```python
from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend
from deepagents.middleware.skills import SkillsMiddleware

backend = FilesystemBackend(root_dir=".", virtual_mode=True)

skills_middleware = SkillsMiddleware(
    backend=backend,
    sources=[("/skills", "Project")],  # resolves to ./skills/<name>/SKILL.md
)

agent = create_deep_agent(
    model="openai:gpt-5.5",
    backend=backend,
    middleware=[skills_middleware],
)
```

The model sees each skill's `name` + `description` up front; it reads
`skills/<name>/SKILL.md` (and from there, `instructions.md` / `examples.md`
by relative path) only when the task actually needs it.
