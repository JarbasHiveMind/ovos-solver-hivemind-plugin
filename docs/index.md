# ovos-solver-hivemind-plugin documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u) && python3 -c 'import re,pathlib;[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",pathlib.Path("docs/index.md").read_text(),re.S|re.M)]'
see: ../README.md
-->

The solver lets an OVOS application take its answers from a HiveMind server.

## Quickstart

With an identity saved as in the [README](../README.md#quickstart):

```python
from ovos_hivemind_solver import HiveMindSolver

solver = HiveMindSolver(config={"autoconnect": True})
print(solver.get_spoken_answer("what is the speed of light"))
```

```text
you said what is the speed of light (en-us)
```

## Pages

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | the identity file, the settings and the language |
| [Solver integration](solver-integration.md) | use in a persona, how an answer is collected, and the limits |
