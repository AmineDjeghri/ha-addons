# Live TV

Self-hosted Stremio/Nuvio addon that merges several live-sports and live-TV addons into one
football catalog. Source code and docs: <https://github.com/AmineDjeghri/live-tv-addon>.

The add-on installs the pinned release wheel of that project at build time (like `beets`
installs from PyPI), so the image is built on your Home Assistant box and no registry is used.

## Install in Stremio

1. Start the add-on and open **Live TV** in the sidebar (ingress): the admin page shows the
   install URL with your access token.
2. Stremio and Nuvio need HTTPS: route a hostname to `http://<ha-host>:7000` with the
   Cloudflared add-on, then install `https://<hostname>/<token>/manifest.json`.

## Options

| Option | Default | Effect |
| --- | --- | --- |
| `logging_level` | `INFO` | Log level |
| `admin_url` | empty | Where the Stremio *Configure* button leads: the admin page as your device reaches it |
| `access_token` | empty | Secret path segment of the Stremio routes; generated and stored when empty |
| `source_*_manifest_url` | empty | First-start seeds of the four sources (they hold tokens); can also be added in the admin page |

Options are read at container start. Source URLs only seed the first start; later edits are
made in the admin page.

## Files

- `/data`: `settings.json` and the catalog cache (kept across updates).
- `/addon_configs/<slug>_live-tv`: user-editable files such as `aliases.yaml` (mounted at `/config`).

## Versioning

`config.yaml` `version:` mirrors the upstream release tag (no `v`), and the Dockerfile pins the
same value as `LIVE_TV_VERSION`. Bump both together.
