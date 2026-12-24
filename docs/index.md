# ovos-solver-hivemind-plugin documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/, ovos_hivemind_solver/__init__.py
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u) && python3 -c 'import re,pathlib;[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",pathlib.Path("docs/index.md").read_text(),re.S|re.M)]'
see: ../README.md
-->

The solver lets a program that loads OVOS solvers take its answers from a HiveMind server.

## Quickstart

Set up the server and save the identity as in the [README](../README.md#quickstart). The install command for the client machine is:

```bash
uv pip install --prerelease=allow ovos-solver-hivemind-plugin
```

Then ask a question:

```python
from ovos_hivemind_solver import HiveMindSolver

solver = HiveMindSolver(config={"autoconnect": True})
print(solver.get_spoken_answer("what is the speed of light"))
solver.hm.close()
```

The result is the text that the server speaks, or `None` when it speaks nothing.

## Pages

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | the identity file, the settings and the language |
| [Solver integration](solver-integration.md) | use in a persona, how the solver collects an answer, and the limits |
