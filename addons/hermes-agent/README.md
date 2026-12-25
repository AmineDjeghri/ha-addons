# Hermes-agent (experimental)

The official [Hermes Agent](https://hub.docker.com/r/nousresearch/hermes-agent) image,
unchanged, with its Webapp in the Home Assistant sidebar.

## Setup

1. Install and start the add-on.
2. Add this to `config.yaml` (see [Files](#files)). If `webapp:` or `dashboard:` already
   exists, edit it instead.

   ```yaml
   webapp:
     enabled: true
     host: 0.0.0.0
     port: 9120
   dashboard:
     basic_auth:            # Webapp sign-in, not a Home Assistant account
       username: hermes
       password: "choose-one"  # pragma: allowlist secret
     trusted_proxies:       # Home Assistant ingress, same on every install; keep as is
       - "172.30.32.2"
   ```

3. Put API keys in `.env`, next to `config.yaml`.
4. Restart the add-on, turn on **Show in sidebar** and open it.

Never use the same messaging bot token in two running add-ons.

## Direct access

To open the Webapp without ingress, set a host port for `9120` under **Network**, then go to
`http://homeassistant.local:<port>`. It is plain HTTP: use it on a trusted network only.

The API ports (`8642`, `8643`) answer outside the add-on only with `API_SERVER_HOST=0.0.0.0`
and an `API_SERVER_KEY` in that profile's `.env`.

## Files

| Inside the add-on | On Home Assistant | Contents |
|---|---|---|
| `/opt/data` | `/addon_configs/<repository>_hermes-agent` | Config, keys, memory, sessions, `workspace/` |
| `/media` | `/media` | Home Assistant media |

Hermes does not run as `root`. To let it write to a media folder that `root` owns, run
this in Advanced SSH:

```bash
chown -R 10000:10000 /media/music
```

## Extra tools

The image has no `gh` or other personal tools. Put them in `/opt/data/.local/bin`: it is
on the `PATH` and survives updates. Their settings live in `/opt/data/home`.

## Backups

- **Included:** `/opt/data` and the add-on image (about 1.5 GB, estimated).
- **Excluded:** `/media`, downloads, caches, `node_modules`, `.venv`.

## Version

The first three numbers are the Hermes version. A fourth marks our own changes.
