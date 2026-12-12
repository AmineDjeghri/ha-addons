# Live TV

Self-hosted Stremio/Nuvio addon that merges several live-sports and live-TV addons into one
football catalog. Source code: <https://github.com/AmineDjeghri/live-tv-addon>. Documentation:
<https://aminedjeghri.github.io/live-tv-addon/>.

The image is built on your Home Assistant box from the pinned release wheel of that project.

## Install in Stremio

1. Start the add-on and open **Live TV** in the sidebar (ingress): the admin page shows the
   install URL with your access token.
2. Stremio and Nuvio need HTTPS: route a hostname to `http://<ha-host>:7000` with the
   Cloudflared add-on, then install `https://<hostname>/<token>/manifest.json`.

## Options

| Option | Required | Default | Effect |
| --- | --- | --- | --- |
| `logging_level` | No | `INFO` | Log level |
| `admin_url` | No | empty | Where the Stremio *Configure* button leads: the admin page as your device reaches it |
| `access_token` | No | empty | Secret path segment of the install URL; empty: generated and stored on first start. Read it in the admin page |
| `source_nuvio_live_sports_manifest_url` | No | empty | Manifest URL of the Nuvio Live Sports addon, from your AIOStreams export (holds a token) |
| `source_cnc_manifest_url` | No | empty | Same, CNCVerse Bridge |
| `source_pengu_manifest_url` | No | empty | Same, PenguPlay |
| `source_sports_streams_manifest_url` | No | empty | Same, Sports Streams |

No option is required, and every source can be added in the admin page instead. With no source
the catalog stays empty, so add at least one, in the options or in the admin page.

The public HTTPS URL of the add-on (for example the hostname routed by the Cloudflared add-on)
is not an option: enter it in the admin page, **Public base URL**, and it completes the install URL.

Options are read at container start. Source URLs only seed the first start; later edits are
made in the admin page.

## Files

- `/data`: `settings.json` and the catalog cache (kept across updates).
- `/config` (add-on config folder): user-editable files such as `aliases.yaml`.

## Versioning

`version:` mirrors the upstream release tag (no `v`) and selects the wheel the Dockerfile installs
(via `BUILD_VERSION`). `upstream-bump.yml` keeps it up to date; do not edit it by hand.
