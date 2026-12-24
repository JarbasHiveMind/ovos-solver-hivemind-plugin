# ovos-solver-hivemind-plugin
<!-- agent-hint
covers: what the solver does, how to set it up and how to ask one question
source: ovos_hivemind_solver/__init__.py, pyproject.toml
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("README.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'opm.solver.question' pyproject.toml && grep -q 'app_name="ovos-solver-hivemind-plugin"' ovos_hivemind_solver/__init__.py
see: docs/index.md
-->

`ovos-solver-hivemind-plugin` is an OVOS question solver that gets its answers from a HiveMind server. It sends the question to [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) and returns the text that the server speaks.

Use it in a program that loads OVOS solvers. For example, [ovos-persona-server](https://github.com/OpenVoiceOS/ovos-persona-server) loads it from a persona and gives an OpenAI-compatible API.

## Quickstart

You need two things: a HiveMind server with an agent, and a client machine for the solver. The agent answers the questions. With no agent, a question gets no answer.

### On the server

Install a prerelease of `hivemind-core` in a virtual environment, with Python 3.11 or later. The stable release does not have `add-client --allow`.

```bash
uv venv
. .venv/bin/activate
uv pip install --prerelease=allow hivemind-core
```

The default agent is OpenVoiceOS on the same machine, so start it first. For a different agent, see [Install and run a server](https://github.com/JarbasHiveMind/HiveMind-core/blob/dev/docs/install-and-run.md).

```bash
hivemind-core add-client --name solver --allow recognizer_loop:utterance
hivemind-core listen
```

`add-client` prints the access key and the password. `--allow` lets the client send the message type of the solver. Without this permission, the server denies each question.

### On the client machine

Install a prerelease of the plugin, with Python 3.10 or later. The stable release does not register the `opm.solver.question` entry point, and it does not read the identity file that these commands write.

```bash
uv venv
. .venv/bin/activate
uv pip install --prerelease=allow ovos-solver-hivemind-plugin
hivemind-client --app ovos-solver-hivemind-plugin set-identity --key <access key> --password <password> \
    --host ws://<server address> --port 5678 --siteid solver
hivemind-client --app ovos-solver-hivemind-plugin test-identity
```

With `pip`, use `pip install --pre -U ovos-solver-hivemind-plugin`.

A good connection makes `test-identity` print this line:

```text
== Identity successfully connected to HiveMind!
```

Ask a question:

```python
from ovos_hivemind_solver import HiveMindSolver

solver = HiveMindSolver(config={"autoconnect": True})
print(solver.get_spoken_answer("what is the speed of light"))
print(solver.get_spoken_answer("que horas são", {"lang": "pt-pt"}))
solver.hm.close()
```

`get_spoken_answer` returns the text that the server speaks. It returns `None` when the server speaks nothing.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Index](docs/index.md) | a short start and the reading order |
| [Configuration](docs/configuration.md) | the identity file, the settings and the language |
| [Solver integration](docs/solver-integration.md) | use in a persona, how the solver collects an answer, and the limits |
| [HiveMind community docs: client library](https://jarbashivemind.github.io/HiveMind-community-docs/developers/client-library/) | the client library that the solver uses to connect |

## Credits

This work was sponsored by VisioLab, part of
[Royal Dutch Visio](https://visio.org/), the research and education center for
assistive technology for blind and visually impaired people.

## License

MIT, as `pyproject.toml` declares.
