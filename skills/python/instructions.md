# Python — Instructions

## Style

- Target Python 3.12. Use built-in generics (`list[str]`, `dict[str, int]`,
  `X | None`) instead of `typing.List`/`Optional`.
- Type-hint public function signatures. Skip hints on short, obvious local
  helpers.
- Prefer `pathlib.Path` over `os.path` for filesystem paths.
- Prefer f-strings over `.format()` or `%`.
- Use `dataclasses` for plain data containers; use `pydantic.BaseModel` only
  when the data crosses a validation boundary (API input, config file, LLM
  tool arguments).
- Keep functions small and single-purpose. Extract a helper when a function
  mixes more than one level of abstraction.
- No bare `except:`. Catch the narrowest exception type that can actually be
  raised.
- Don't add comments that restate the code. Comment only the non-obvious
  "why" (a workaround, a subtle invariant).

## Dependencies

- This project uses `uv` (see `uv.lock`, `pyproject.toml`, `.python-version`).
  Add a dependency with `uv add <package>`, not a bare `pip install`.
- Prefer the standard library first. Reach for a third-party package only
  when the stdlib genuinely can't do it reasonably.
- When a library choice matters (e.g. `requests` vs. `httpx`, `json` vs.
  `orjson`), state the tradeoff in one line rather than silently picking one.

## Error handling

- Validate only at boundaries: user input, file I/O, network calls,
  environment variables (`os.getenv` with a clear failure if required and
  missing). Don't defensively check invariants that internal code already
  guarantees.
- Let unexpected exceptions propagate with their original traceback rather
  than swallowing them into a generic message.
- For CLI scripts, fail with a clear `sys.exit(f"error: ...")`-style message
  on expected failure modes (missing file, bad argument) rather than a raw
  traceback.

## Async

- Use `asyncio` only when the task is actually I/O-bound and concurrency
  matters. Don't wrap purely synchronous code in `async def` for no reason.
- Use `asyncio.gather` for independent concurrent calls; a plain loop with
  `await` for a sequential dependency chain.

## Testing

- Use `pytest`, not `unittest`, for new tests.
- One behavior per test function; name it `test_<unit>_<condition>_<expected>`.
- Prefer a real, minimal fixture over a mock when the dependency is cheap
  (e.g. an in-memory dict, a temp file via `tmp_path`). Mock only external
  services (network, paid APIs).

## Notebooks

- This project tracks `.ipynb` files (see `01-basicdeepagents.ipynb`,
  `02-backends.ipynb`, `03.contextengineering.ipynb`). When asked to add to a
  notebook, keep one concept per cell and prefer a short markdown cell above
  a code cell introducing what it demonstrates.

## Checklist before returning code

- [ ] Runs without a `NameError`/`ImportError` on first read-through.
- [ ] Type hints on public signatures.
- [ ] No unused imports or dead code left in from drafting.
- [ ] Errors handled only at real boundaries, not defensively everywhere.
- [ ] If a new dependency was introduced, it's named explicitly with the
      `uv add` command the user would run.
