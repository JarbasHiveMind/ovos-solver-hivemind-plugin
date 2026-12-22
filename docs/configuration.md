# Configuration
<!-- agent-hint
covers: the identity file, the settings of the solver and the language of a question
source: ovos_hivemind_solver/__init__.py:HiveMindSolver.connect
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/configuration.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'websocket_ping_interval' ovos_hivemind_solver/__init__.py
see: solver-integration.md
-->

This page sets where the solver connects and how it asks.

## Identity

The host, port, access key, password and site id come from `~/.config/hivemind/_identity.json`. The settings of the solver cannot hold them. Write the file with:

```bash
hivemind-client --shared set-identity --key <access key> --password <password> \
    --host ws://<server address> --port 5678 --siteid solver
```

Without `--shared`, `set-identity` does not create this file. Every program of the user that has no identity of its own uses the same file.

The client pins the key of the server on the first contact. When the server key changes, run `hivemind-client forget-server`.

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `autoconnect` | `false` | connect when the solver is built; otherwise call `solver.connect()` |
| `useragent` | `ovos-hivemind-solver` | the name of the client that the server sees |
| `site_id` | from the identity file | the site of this connection |
| `lang` | `en-us` | language of a question that gives none |
| `websocket_ping_interval` | `10` | seconds between keepalive pings; `0` turns them off, `null` uses the default of the client library |
| `websocket_ping_timeout` | `5` | seconds to wait for a pong; `null` uses the default of the client library |

## Language

`get_spoken_answer(query, {"lang": "pt-pt"})` sends that language. With no language there, the solver sends the `lang` setting.

`spoken_answer(query, lang="pt-pt")`, the method of the OVOS solver base class, also sends that language. `spoken_answer(query)` with no `lang` first runs the language detection plugin of the OVOS configuration. That plugin can send the text of the question to an online service, and the call raises an error when the service is not reachable. Give `lang` to skip the detection.

---
[← Index](index.md) · [Home](index.md) · [Solver integration →](solver-integration.md)
