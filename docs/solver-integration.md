# Solver integration
<!-- agent-hint
covers: how to use the solver in a persona, how it collects an answer and its limits
source: ovos_hivemind_solver/__init__.py
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/solver-integration.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]' && grep -q 'ovos.utterance.handled' ovos_hivemind_solver/__init__.py && grep -q 'timeout=5' ovos_hivemind_solver/__init__.py
see: index.md
-->

This page puts the solver in a persona, tells how it collects an answer and lists its limits.

## In a persona

The plugin registers `ovos-solver-hivemind-plugin` in the `opm.solver.question` entry point group. Save this persona as `hive.json`:

```json
{
  "name": "HiveMind",
  "handlers": ["ovos-solver-hivemind-plugin"],
  "ovos-solver-hivemind-plugin": {"autoconnect": true}
}
```

The HiveMind server must have a client for the persona server, with permission for `recognizer_loop:utterance`. Do the steps of [On the server](../README.md#on-the-server). Then, on the machine of the persona server, install the packages with Python 3.11 or later:

```bash
uv venv
. .venv/bin/activate
uv pip install --prerelease=allow ovos-solver-hivemind-plugin ovos-persona-server
```

This install gives the `hivemind-client` command. Use it to [save the identity](configuration.md#identity). Then start the persona server:

```bash
ovos-persona-server --persona hive.json
```

The persona gives this solver only the last message of a chat.

Without `"autoconnect": true`, the persona gets no answer from this solver, and the log shows `not connected to HiveMind`.

## How the solver collects an answer

```mermaid
sequenceDiagram
    participant A as application
    participant S as solver
    participant H as HiveMind server
    A->>S: get_spoken_answer(query)
    S->>H: recognizer_loop:utterance
    H-->>S: speak
    H-->>S: speak
    H-->>S: ovos.utterance.handled
    S-->>A: the speak texts, one on each line
```

- The solver waits up to `timeout` seconds, 5 by default. `timeout` is a parameter of `get_spoken_answer`.
- `ovos.utterance.handled` ends the wait.
- When a `speak` arrives but `ovos.utterance.handled` does not, the solver waits 5 more seconds after that time. It does this again after each of these waits that gets a `speak`.
- With no `speak`, the result is `None`, so a chain of solvers can try the next one.
- `spoken_answer` and a persona use the default `timeout`.

When `context` has a `session`, the solver sends that session with the question.

## Limits

- `connect()` waits for the handshake. While the server is down, the call does not return.
- While the client tries to connect to the server again, `get_spoken_answer` raises `RuntimeError`. It does not return `None` in this condition.
- After the client stops its connection, `get_spoken_answer` raises `ValueError`. The client stops after `solver.hm.close()`, a refused identity or a changed server key. Make a new solver to ask again.
- Use one solver object for one question at a time. Two questions at the same time share one answer buffer.
- The solver collects each `speak` that reaches its client during the wait. It does not compare the session of a `speak` with the question.
- `get_spoken_answer` does not accept the `lang` and `units` arguments of the OVOS solver base class. A call with `lang=` or `units=` raises `TypeError`. The second positional argument is `context` and the third is `timeout`, so do not give a language or units by position. Use `spoken_answer`, or put the language in [`context`](configuration.md#language).

## An open connection

`solver.bind(client)` stores a `HiveMessageBusClient` that is already open. `bind` does not listen for `speak`, so the solver gets no answer through this client ([issue 36](https://github.com/JarbasHiveMind/ovos-solver-hivemind-plugin/issues/36)). Use `connect()`.

---
[← Configuration](configuration.md) · [Home](index.md)
