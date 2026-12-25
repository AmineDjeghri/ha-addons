# Hermes-agent

The official [Hermes Agent](https://hub.docker.com/r/nousresearch/hermes-agent) image,
unchanged, with its Webapp in the Home Assistant sidebar.

## Setup

1. Install and start the add-on.
2. Add this to `/addon_configs/ffaaaf16_hermes-agent/config.yaml`, which you can edit with
   Home Assistant's **File editor** add-on (first turn off **Enforce Basepath** in its
   configuration, or it cannot open `/addon_configs`). If `webapp:` or `dashboard:` already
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
       secret: ""           # keeps you signed in across restarts, see below
     trusted_proxies:       # Home Assistant ingress, same on every install; keep as is
       - "172.30.32.2"
   ```

3. Set `secret` to a random value, for example the output of `openssl rand -base64 32` in
   Advanced SSH, and keep it private. It signs your sign-in session: left empty, Hermes makes
   a new one at each start and you must sign in again after every restart or update.
4. Put API keys in `.env`, next to `config.yaml`.
5. Restart the add-on, turn on **Show in sidebar** and open it.

Never use the same messaging bot token in two running add-ons.

## Direct access

Set a host port for `9120` under **Network**. It is plain HTTP: trusted networks only.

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

Put them in `/opt/data/.local/bin`; it survives updates.

## Backups

- **Included:** `/opt/data` and the add-on image (about 1.5 GB, estimated).
- **Excluded:** `/media`, downloads, caches, `node_modules`, `.venv`.

## Version

The first three numbers are the Hermes version. A fourth marks our own changes.
