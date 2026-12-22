# AGENTS.md: ovos-solver-hivemind-plugin

An OVOS question solver that asks a HiveMind server.

## Map

- `ovos_hivemind_solver/__init__.py`: `HiveMindSolver`.
- `tests/`: tests that drive the solver against an in-process server from `hivescope`.
- `docs/`: start at `docs/index.md`.

## Set up and test

Use your own venv in the clone, never a shared one.

```bash
uv venv && uv pip install --prerelease=allow -e ".[test]"
.venv/bin/pytest tests/
```

## Rules

- `get_spoken_answer` returns `None` when it has no answer, so the next solver can try.
- Credentials come from the identity file only. Never read them from `config`, and never log them.
- The entry point group is `opm.solver.question`. A test forbids `neon.plugin.solver`.
- The license is MIT.

## Contributions

- Open a draft pull request against `dev`. Use conventional commits, with `feat:` only for a capability that a user can see.
- Dependencies are floor pins in `pyproject.toml`, with no lock file and no install from git.
- Do not edit `version.py` or `CHANGELOG.md`.
- A regression test fails without the fix and passes with it.
- An agent opens every pull request and issue with a line that names its model and says that no person reviewed the text.
