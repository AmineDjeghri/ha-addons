# Hermes-agent — experimental

The official [`nousresearch/hermes-agent`](https://hub.docker.com/r/nousresearch/hermes-agent)
image, run as a Home Assistant add-on with the Webapp in the sidebar.

Hermes runs as the image ships it. No source patches, no proxy, no wrapper, no add-on options:
settings live in `config.yaml` and keys in `.env`, both in the add-on config folder.

## Webapp setup

The sidebar page is the Hermes Webapp. Hermes cannot see your Home Assistant login,
so the Webapp asks for its own; it is **not** a Home Assistant account. Add this once
to `config.yaml` in the add-on config folder (see [Data](#data)), then restart:

```yaml
webapp:
  enabled: true
  host: 0.0.0.0
  port: 9120
dashboard:
  basic_auth:          # the Webapp uses this login too
    username: hermes
    password: "choose-one"  # pragma: allowlist secret
```

Edit a `webapp:` or `dashboard:` block that is already there instead of adding a
second one. Until then the sidebar page shows "502 Bad Gateway". No port is
published. `config.yaml` is included in backups.

## Writing to media

Hermes runs as user `10000`, never as `root`. It can read `/media`, but it cannot
change folders that belong to `root`. If Hermes must write somewhere (for example
a music library it tags or downloads into), run this once in the Advanced SSH
add-on:

```bash
chown -R 10000:10000 /media/music
```

Only do it for folders Hermes writes to. Add-ons running as `root` keep their access.
Folders that another program creates there later belong to it again.

## Version

The first three numbers are the Hermes image version. A fourth number marks our
own changes on it (`1.1.1.1`).

## Data

| What | Where | In backups |
|---|---|---|
| Hermes and its tools | Inside the image | No |
| Config, keys, memories, skills, sessions, `~` | `/opt/data` | Yes |
| Your repositories | `/opt/data/workspace` | Yes |
| Home Assistant media | `/media` | No, not part of the add-on |
| Downloads and caches (`installs`, `tools`, `lsp`, package stores, `node_modules`, `.venv`) | `/opt/data` | No |

`/opt/data` is the add-on's config folder. From the Advanced SSH add-on it is
`/addon_configs/<repository>_hermes-agent`.

## Not included

Web terminal, OpenAI API port, Desktop backend, the deprecated dashboard, Homebrew, Go, and choosing
a Hermes git ref. The Hermes version is the image tag.

## Trying it next to another Hermes add-on

It starts with empty data and publishes no ports. Use a **different** messaging bot
token: two gateways cannot share one.

## Checklist

1. The add-on starts and the log shows the gateway running under s6.
2. The Webapp opens from the sidebar, and a chat answers.
3. Create a second profile. The same gateway serves it.
4. Restart the gateway from the Webapp; it comes back and serves every profile.
5. Restart the add-on; both profiles and their data come back.
