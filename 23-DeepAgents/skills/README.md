# Skills

Domain skills for deep agents built in this folder, following the
[Agent Skills specification](https://agentskills.io/specification) that
`deepagents.middleware.skills.SkillsMiddleware` implements.

## Layout

```
skills/
├── python/
│   ├── SKILL.md         # required: YAML frontmatter (name, description) + overview
│   ├── instructions.md  # coding standards and decision rules
│   └── examples.md      # worked code patterns
├── langgraph/            # LangGraph / deepagents agent-building knowledge
├── aws/                   # boto3 / AWS infrastructure knowledge
└── report-writer/         # formats a finished answer into a saved Markdown report
```

Each `SKILL.md`'s directory name must match its frontmatter `name:` exactly
(the spec requires this, and `SkillsMiddleware` validates it). `SKILL.md`
only summarizes when/how to use the skill — the actual standards and
patterns live in `instructions.md` and `examples.md`, which `SKILL.md`
points the agent to read.

## Wiring into an agent

```python
from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend
from deepagents.middleware.skills import SkillsMiddleware

backend = FilesystemBackend(root_dir=".", virtual_mode=True)

agent = create_deep_agent(
    model="openai:gpt-5.5",
    backend=backend,
    middleware=[SkillsMiddleware(backend=backend, sources=[("/skills", "Project")])],
)
```

The agent sees every skill's name + description up front (progressive
disclosure) and reads a skill's full `SKILL.md`, `instructions.md`, and
`examples.md` only when a task actually matches it. See the `langgraph`
skill's `examples.md` (§6) for the same snippet with more context, and
`AGENTS.md` in the project root for how this fits the rest of the project's
architecture.
