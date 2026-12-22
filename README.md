# ovos-solver-hivemind-plugin
<!-- agent-hint
covers: what the solver does, how to set it up and one question with its answer
source: ovos_hivemind_solver/__init__.py, pyproject.toml
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("README.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'opm.solver.question' pyproject.toml
see: docs/index.md
-->

`ovos-solver-hivemind-plugin` runs in an OVOS device or application and asks a HiveMind server: it is an OVOS question solver that sends the question to [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) and returns what the server speaks.

A persona or another program that loads OVOS solvers can use it, for example [ovos-persona-server](https://github.com/OpenVoiceOS/ovos-persona-server), which gives an OpenAI-compatible API, or [ovos-MoS](https://github.com/TigreGotico/ovos-MoS), which combines solvers.

## Quickstart

On the server, add a client that may send utterances. `add-client` prints the access key and the password.

```bash
hivemind-core add-client --name solver --allow recognizer_loop:utterance
hivemind-core listen
```

On the device, install the plugin and save the identity. The solver reads the shared identity file, so `set-identity` needs `--shared`.

```bash
uv pip install --prerelease=allow ovos-solver-hivemind-plugin
hivemind-client --shared set-identity --key <access key> --password <password> \
    --host ws://<server address> --port 5678 --siteid solver
hivemind-client test-identity
```

`test-identity` prints:

```text
== Identity successfully connected to HiveMind!
```

Ask a question:

```python
from ovos_hivemind_solver import HiveMindSolver

solver = HiveMindSolver(config={"autoconnect": True})
print(solver.get_spoken_answer("what is the speed of light"))
print(solver.get_spoken_answer("que horas sao", {"lang": "pt-pt"}))
solver.hm.close()
```

The output below is from a test server whose only skill repeats the question and its language.

```text
you said what is the speed of light (en-us)
you said que horas sao (pt-pt)
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Index](docs/index.md) | a short start and the reading order |
| [Configuration](docs/configuration.md) | the identity file, the settings and the language |
| [Solver integration](docs/solver-integration.md) | use in a persona, how an answer is collected, and the limits |

## Credits

This work was sponsored by VisioLab, part of
[Royal Dutch Visio](https://visio.org/), the research and education center for
assistive technology for blind and visually impaired people.

## License

MIT, as `pyproject.toml` declares.
