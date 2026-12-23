# Python — Examples

Worked patterns to match the *shape* of, not to copy verbatim.

## 1. Small CLI script with clear failure messages

```python
from __future__ import annotations

import sys
from pathlib import Path


def load_config(path: Path) -> dict[str, str]:
    if not path.exists():
        sys.exit(f"error: config file not found: {path}")
    lines = path.read_text(encoding="utf-8").splitlines()
    return dict(line.split("=", 1) for line in lines if line.strip())


def main() -> None:
    config = load_config(Path("app.env"))
    print(config.get("MODEL", "default-model"))


if __name__ == "__main__":
    main()
```

## 2. Dataclass vs. pydantic

```python
from dataclasses import dataclass


@dataclass
class Point:
    """Internal-only value; no external validation needed."""
    x: float
    y: float
```

```python
from pydantic import BaseModel, Field


class ToolInput(BaseModel):
    """Crosses a boundary: an LLM tool call's arguments."""
    query: str = Field(min_length=1)
    max_results: int = Field(default=5, ge=1, le=50)
```

## 3. Async concurrent fetch

```python
import asyncio
import httpx


async def fetch_all(urls: list[str]) -> list[httpx.Response]:
    async with httpx.AsyncClient() as client:
        return await asyncio.gather(*(client.get(url) for url in urls))
```

## 4. Pytest test

```python
import pytest

from mypackage.parsing import parse_duration


def test_parse_duration_minutes_returns_seconds() -> None:
    assert parse_duration("5m") == 300


def test_parse_duration_invalid_unit_raises() -> None:
    with pytest.raises(ValueError):
        parse_duration("5x")
```

## 5. Using `uv` for a new dependency

```bash
uv add tavily-python
```

Then import normally:

```python
from tavily import TavilyClient
```
