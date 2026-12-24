# Hermes-agent — experimental

The official [`nousresearch/hermes-agent`](https://hub.docker.com/r/nousresearch/hermes-agent)
image, plus two things Home Assistant needs:

- add-on options become environment variables (`run.py`);
- the dashboard is reachable through ingress (`nginx.conf`).

Gateways, restarts and profiles are handled by the image itself. No source patches.

## Options

`env_vars`: a list of `name` / `value` pairs, for example provider API keys.

## Data

| What | Where | In backups |
|---|---|---|
| Hermes and its tools | Inside the image | No |
| Config, keys, memories, skills, sessions, `~` | `/opt/data` | Yes |
| Your repositories | `/opt/data/workspace` | Yes |
| Downloads and caches (`installs`, `tools`, `lsp`, package stores, `node_modules`, `.venv`) | `/opt/data` | No |

`/opt/data` is the add-on's config folder. From the Advanced SSH add-on it is
`/addon_configs/<repository>_hermes-agent`.

## Not included

Web terminal, OpenAI API port, Desktop backend, Webapp, Homebrew, Go, and choosing
a Hermes git ref. The Hermes version is the image tag.

## Trying it next to another Hermes add-on

It starts with empty data and publishes no ports. Use a **different** messaging bot
token: two gateways cannot share one.

## Checklist

1. The add-on starts and the log shows the gateway running under s6.
2. The dashboard opens from the sidebar, and the chat tab connects.
3. Create a second profile and start its gateway.
4. Restart one profile's gateway; the other keeps running.
5. Restart the add-on; both profiles and their data come back.
