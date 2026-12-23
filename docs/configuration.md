# Configuration
<!-- agent-hint
covers: the identity file, the settings of the solver and the language of a question
source: ovos_hivemind_solver/__init__.py:HiveMindSolver.connect, ovos_hivemind_solver/__init__.py:HiveMindSolver.get_spoken_answer
generated: no
verify: grep -q 'app_name="ovos-solver-hivemind-plugin"' ovos_hivemind_solver/__init__.py && for k in autoconnect useragent site_id lang websocket_ping_interval websocket_ping_timeout; do grep -q "config.get(\"$k\"" ovos_hivemind_solver/__init__.py && grep -q "^| \`$k\`" docs/configuration.md || exit 1; done
see: solver-integration.md
-->

This page tells you where the solver connects and how it asks.

## Identity

The solver connects with the identity of the application `ovos-solver-hivemind-plugin`. The host, port, access key and password come from that identity file. The settings of the solver cannot hold them.

The file is `~/.config/hivemind/ovos-solver-hivemind-plugin/_identity.json`. `XDG_CONFIG_HOME` replaces `~/.config`. Write the file with this command:

```bash
hivemind-client --app ovos-solver-hivemind-plugin set-identity --key <access key> --password <password> \
    --host ws://<server address> --port 5678 --siteid solver
```

- When this file does not exist, the solver reads the shared `~/.config/hivemind/_identity.json`, if that file exists. The log shows a warning.
- When neither file exists, `connect()` raises `RuntimeError`.

## Keys

The client pins the key of the server on the first contact. When the server key changes, run this command on the client machine:

```bash
hivemind-client --app ovos-solver-hivemind-plugin forget-server
```

The server also pins the key of the client. The client keeps its private key in the folder of the identity file, so keep that folder.

A move from the shared file to the application file changes the client key. The server then refuses a client that keeps the same access key. Run this command on the server:

```bash
hivemind-core reset-noise-pin <node id>
```

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `autoconnect` | `false` | `true` connects when you build the solver, and with `false` you call `solver.connect()` |
| `useragent` | `ovos-hivemind-solver` | the client name that the server sees |
| `site_id` | from the identity file | the site of this connection |
| `lang` | `en-us` | the language of a question that gives none |
| `websocket_ping_interval` | `10` | seconds between keepalive pings, or `0` for no pings |
| `websocket_ping_timeout` | `5` | seconds to wait for a pong |

With `null` in a ping setting, `hivemind-bus-client` selects the value. Keep the timeout lower than the interval, or the client uses half of the interval.

## Language

`get_spoken_answer` has no `lang` argument. Put the language in `context`, for example `get_spoken_answer(query, {"lang": "pt-pt"})`. The solver uses the first value that it finds:

1. `context["session"]["lang"]`
2. `context["lang"]`
3. the `lang` setting

`spoken_answer` is the method of the OVOS solver base class, and it has a `lang` argument. `spoken_answer(query, lang="pt-pt")` sends that language.

With no `lang`, `spoken_answer` runs the language detection plugin of the OVOS configuration. The default plugin, `ovos-lang-detector-plugin-server`, sends the text to a public translate server. Give `lang` to skip the detection.

- For a query that you give by position, the detection runs only when the query has two or more words. The call raises an error when no server answers.
- For a query that you give as `query=`, the detection runs for one word too. When it fails, the log shows the error, and the solver uses the `lang` setting.

---
[Home](index.md) · [Solver integration →](solver-integration.md)
