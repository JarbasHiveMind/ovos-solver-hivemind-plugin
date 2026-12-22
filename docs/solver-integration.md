# Solver integration
<!-- agent-hint
covers: how to use the solver in a persona and how it collects an answer
source: ovos_hivemind_solver/__init__.py
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/solver-integration.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'ovos.utterance.handled' ovos_hivemind_solver/__init__.py
see: index.md
-->

This page puts the solver in a persona and states how long it waits.

## In a persona

```json
{
  "name": "HiveMind",
  "solvers": ["ovos-solver-hivemind-plugin"],
  "ovos-solver-hivemind-plugin": {"autoconnect": true}
}
```

Start a server for it with `ovos-persona-server --persona hive.json`. The plugin is in the `opm.solver.question` entry point group.

## How an answer is collected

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

- The solver waits `timeout` seconds, 5 by default, for the answer to start. `timeout` is a parameter of `get_spoken_answer`.
- After a `speak`, it waits 5 more seconds, and again after each further `speak`.
- `ovos.utterance.handled` ends the wait.
- With no `speak`, the result is `None`, so a chain of solvers can try the next one.
- The result is also `None` when the client may not send `recognizer_loop:utterance`.

`connect()` waits until the server answers the handshake. A server that is down holds the call.

A persona or program that has a solver with no `connect()` call gets `None`, and the log says `not connected to HiveMind`.

## An open connection

`solver.bind(client)` stores a `HiveMessageBusClient` that is already open. A solver with a bound client gets no answer, because `bind` does not listen for `speak` ([issue 36](https://github.com/JarbasHiveMind/ovos-solver-hivemind-plugin/issues/36)). Use `connect()`.

---
[← Configuration](configuration.md) · [Home](index.md)
