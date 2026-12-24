# AGENTS.md: ovos-solver-hivemind-plugin

An OVOS question solver that asks a HiveMind server.

## Map

- `ovos_hivemind_solver/__init__.py`: `HiveMindSolver`.
- `tests/`: unit tests with a mock client, and tests against a server from `hivescope`.
- `docs/`: start at `docs/index.md`.

## Set up and test

Use your own venv in the clone, never a shared one.

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest tests/
```

## Rules

- `get_spoken_answer` must return `None` when it has no answer, so the next solver can try. While the client tries to connect again, it raises `RuntimeError`. After the client stops, for example on `solver.hm.close()`, it raises `ValueError`.
- The solver connects with the identity of the application `ovos-solver-hivemind-plugin`. A test enforces it.
- Credentials come from the identity file only. Never read them from `config`, and never log them.
- The entry point group is `opm.solver.question`. A test forbids `neon.plugin.solver`.
- `pyproject.toml` declares the license MIT.

## Contributions

- Open a draft pull request against `dev`. Use conventional commits, with `feat:` only for a capability that a user can see.
- Declare dependencies in `pyproject.toml` with a floor pin, with no lock file and no install from git.
- Do not edit `version.py` or `CHANGELOG.md`.
- A regression test fails without the fix and passes with it.
- An agent opens every pull request and issue with a line that names its model and says that no person reviewed the text.
