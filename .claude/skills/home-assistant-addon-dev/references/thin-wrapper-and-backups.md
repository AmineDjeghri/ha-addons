# Wrapping an official image, and keeping backups small

## Before designing

0. Read the installed add-on's live options (which surfaces are switched on, which ports are mapped) and ask
   which clients connect directly, then pick what the new add-on serves. Building from the upstream default
   surface can ship a page the user has disabled and omit the one they use. Before proposing image additions,
   inventory the tools their scheduled jobs and repos call against the image's package list. Add none up front:
   personal tools go in the persistent home, an OS package only when something in use fails without it.

1. Check whether upstream publishes its own image (registry tags, repo `Dockerfile`, `docker/` scripts) before
   building one or installing the app at startup. An official image often already has supervision, profile
   reconciliation and ingress-friendly settings, so old add-on patches may be obsolete on the current tag.
2. Target shape: a two-line Dockerfile (`FROM <official>:<tag>` + `CMD`, keeping the image's entrypoint as PID 1;
   `init: false`), `ingress_port` set to the app's own web port, and settings in the app's config files. No
   launcher, proxy or add-on options until a test shows upstream cannot do it. Never force the old add-on's
   behaviour back (process topology, supervisor, patches), because upstream may have removed that mode; say
   what behaves differently. Home Assistant itself sends `X-Forwarded-Prefix`, `-Proto` and `-Host`, and
   Supervisor passes them and `Host` through, so a header proxy is redundant, and rewriting `Host`/`Origin`
   sidesteps the app's origin check. Passing the headers is not enough: an app may trust `X-Forwarded-*` only
   from loopback or listed peers, and ingress connects from `172.30.32.2`, so list that address in the app's
   trusted proxies (Hermes: `dashboard.trusted_proxies`).
3. Read the image's service `run` scripts for hardcoded `HOME`/data paths. Prefer mounting storage where the
   image already expects it over overriding env vars, which miss the hardcoded ones
   (`map: - type: app_config`, `path: <image data dir>`; `addon_config` is the legacy type name and logs a warning).
4. Read how the pinned tag authenticates its web UI, and whether that UI is deprecated, BEFORE choosing the
   ingress design. Some apps no longer trust loopback and require a one-use launch link; plan on the app's own
   auth provider instead. A stub-upstream test cannot catch this; the first-run log usually says it.

## Ingress login with the app's own auth provider (Hermes Webapp)

- Keep the login in the app's own `config.yaml` (`dashboard.basic_auth`), not in add-on options: the user
  wants one place per setting. Document the one-time edit over SSH in the README. Non-empty
  `HERMES_DASHBOARD_BASIC_AUTH_*` env vars override the file, so set none from the wrapper.
- Serve the gateway's Webapp, not the deprecated dashboard: `webapp.enabled: true`, `host: 0.0.0.0`,
  `port: 9120` in `config.yaml`, same `dashboard.basic_auth` login, no published port. With no login configured
  nothing is served. `hermes gateway migrate --backends` without `--apply` previews only the host it runs on.
- In current Hermes one gateway serves all profiles; do not document or promise per-profile restarts.
- Verify end to end without Docker: `hermes gateway run --no-supervise` of the pinned version with an empty
  `HOME`/`HERMES_HOME` and a spare port (`HERMES_WEBAPP_DIST` can point at a built bundle). Connect to the
  machine's non-loopback IP, never `127.0.0.1` (loopback peers are trusted by default, so the test passes while
  real ingress gets a 403 on the ws ticket), and list that IP in `trusted_proxies`. Send `Host`,
  `Origin` and the `X-Forwarded-*` headers HA sends with a fake `/api/hassio_ingress/<token>` prefix. Check
  wrong and right password, page and script assets, a ws ticket, the `101` upgrade and the no-login case. Send
  the session cookies as an explicit `Cookie` header: they are scoped to the ingress prefix, which HA strips,
  so a cookie jar silently drops them and fakes a failure.
- The sign-in is the app's own, not a Home Assistant account; wherever it is stored it goes into backups.
  Say so when asked why it exists.
- A session-store `503` with no gateway running is expected. The first run of an isolated home installs
  Python dependencies into it; tell the user, and delete the temp home.

## Ports and in-container callers

- Another add-on (a tunnel, for instance) reaches this one by its internal hostname (`<repo>-<slug>:<port>`), so no
  host port is needed for it. Declare optional `ports:` with a `null` default for direct LAN access; while the old
  add-on still runs, its host ports are taken. A port only answers from outside if the app binds `0.0.0.0` (Hermes
  API: `API_SERVER_HOST` plus `API_SERVER_KEY` in that profile's `.env`).
- A tunnel that goes straight to the app is one more proxy: add its address to the trusted proxies and set the
  app's public URL. Do not expose a password-only agent UI to the public internet; use the app's identity-provider
  sign-in or an access gate in front.
- Scripts that read `/data/options.json` break when the new add-on has no options: read the value from the app's own
  config files. Grep the repos for `options.json` before switching.
- A Hermes profile with `gateway.standalone: true` is only registered on a new install, not started: run
  `hermes -p <profile> gateway start` once, or its API port never listens. A multiplexed (non-standalone) profile
  is served on the default port under `/p/<profile>/v1` with that profile's own key.

## Mapped folders and non-root images

Carry over the `media`/`share` mappings that scheduled jobs actually read or write; check the paths in the jobs
rather than copying the old `map:`. Official images may run the app as a non-root UID, so a mapped folder owned by
`root` is readable but not writable even with `read_only: false`. Test `-r`/`-w` as that UID
(`setpriv --reuid=<uid> --regid=<gid> --clear-groups`), then document a one-time `chown` of only the folders the app
writes to in the add-on README.

## Migrating data from the old add-on

- List what to copy and what to leave, with sizes, and wait for the user's go before copying.
- Copy settings, data, repos, job state and tool logins (job state may live under `~/.config`); leave program
  files, caches, lock/PID files and `auth.json` (the user signs in again).
- Audit the source for what a `.hermes` + workspace copy misses: sibling skill stores that are symlinked into
  (`.agents`), absolute links that will dangle, hand-installed binaries, loose documents, and variables the old
  add-on injected from its options (`HASS_TOKEN`, `HASS_URL`) that are not in `.env`. Skip program folders only
  at the top level, because a same-named folder deeper down can hold a database or a skill file.
- In the official Hermes image, commands run with `HOME=/opt/data/home`, so tool settings go there while
  `workspace/` stays at `/opt/data/workspace`.
- No backward compatibility: move straight to the new add-on's conventions (code finds its files relative to
  itself, Hermes data via `$HERMES_HOME`, tool settings in `~/.config`, fixed paths only where a setting needs
  one) with no old-path fallback or rewrite shim. Old jobs run from the same files you edit, so get a yes to
  pause them first.
- Run the trial copy with scheduled jobs and messaging bots off, or both instances run them. Say this before
  the user copies anything by hand: an old `.env` carries the bot token, so tell them to comment it out before
  the first restart, then confirm in the new add-on's log that no polling conflict appears. A copied
  `config.yaml` also replaces the new add-on's required blocks (sign-in, trusted proxies) and keeps old paths.
- Switch-over order: take the last copy while the old add-on still runs if the script snapshots through
  `docker exec` in it, stop it, then restore bot tokens and resume jobs. A re-copy overwrites tool settings such as
  `.gitconfig`, so redo `gh auth setup-git` after each one. Keep the copy script until that last copy has run.
  If the chat with the user runs in the old add-on, stopping it ends the chat: hand over the remaining steps first.
- Snapshot live SQLite databases, move old absolute paths to the new ones, and keep the old add-on stopped, not
  uninstalled, until the new one is accepted. A second copy at switch-over overwrites data created in the new
  add-on since the trial, so say so. Push notifications need the phone paired with the surviving install.
- A copy plus image builds can push the disk under Hermes's low-space mark. A new "Untitled" session every
  minute with source `push` is its auto-prune question failing to deliver and retrying: check `df` and the
  gateway log, then have the user decide `sessions.auto_prune` for that profile (`false` keeps all history).
- The agent's container sees only its own add-on folder, so write the copy script there and have the user run it
  in Advanced SSH (`/addon_configs/<slug>/...`; Protection mode off for `docker exec`). Give it a `DRY=1` mode;
  stop the destination add-on; keep a copy of what it replaces; delete stale `-wal`/`-shm` beside each replaced
  database (an old log corrupts the new file); `chown` to the image's UID; leave the destination's already-edited
  `config.yaml`/`.env` alone. Test it on a fake tree with stub `docker`/`ha` commands before handing it over.

## Storage rule

Anything rebuildable stays out of backed-up mounts (`/data`, `addon_config`): installs, tool downloads, package
stores, caches. List what the app itself writes into its home under `backup_exclude`; add an entry only for
something that exists or is observed, not guessed from the old add-on.

Supervisor also exports the image into every backup of a locally built add-on (no `image:` key in
`config.yaml`), and `backup_exclude` cannot remove it. Count it in any size estimate and before attributing a
backup's weight to data; publishing a prebuilt image is what removes it.
A non-backed-up `HOME` also loses logins and tool config, so decide where those live explicitly.

Supervisor runs `Path(full_host_path).match(pattern)`, which matches from the right: a bare `cache`, `tools` or
`lsp` also drops same-named folders inside user repos. Anchor top-level entries as `*_<slug>/<dir>`, leave bare
names only for unambiguous ones (`node_modules`, `.venv`, `__pycache__`), and exclude only the rebuildable
subfolders of an app's `cache/` (it may hold user-sent files). Model the matching on a list of must-drop and
must-keep paths before pushing.

`addon_config` vs `/data` is a trade-off to state: `addon_config` is browsable and copyable and can outlive an
uninstall, but user-writable (hand edits can corrupt a live DB). A restore with rebuildable directories
excluded is untested until you actually run one; put it on the checklist.

## Auditing an existing add-on's backup weight (read-only)

1. List HA backups and compare sizes of ones with and without the add-on to get its compressed share.
2. Walk its config folder with the manifest's `backup_exclude` patterns applied as `Path(full).match(pattern)`
   with directory pruning; total the kept bytes by class (rebuildable / repos / real data). Run it as a script
   file. Stale patterns are common after upstream moves its install layout.
3. Read the off-site backup add-on's options (`exclude_addons`, `exclude_folders`): a large add-on is often
   excluded, leaving its data only on the same disk. Those options include the backup password; never repeat it.

## Testing without Docker

Run the real app as above; if the add-on does have a launcher or proxy, assert its env mapping and headers too.
Image build, data ownership, real ingress and restore remain unverified: say so.

## Reading a test install

The add-on log source answers 400 when the add-on is not installed. The host journal keeps a removed or
reinstalled container's output: `ha_get_logs(source="system_service", slug="host", identifier="app_<slug>")`.
Supervisor's own log shows whether a build finished and whether a start was ever attempted; check both before
explaining a reported failure. A repeated install click logs "already installed" and is harmless.

An add-on whose `version` string did not change offers no Update, so the user has to uninstall (losing `/data`)
and reinstall; change the version with each push they are meant to pick up, within the repo's versioning rules.
If the session has no SSH key or `known_hosts` for the HA box, hand the user one copy-paste command (test the
download part yourself) rather than trusting a scanned host key.

## Handing over for a test install

Merging to the add-on repository is one route. For a local add-on, copy the folder to `/addons/<slug>` (download
the branch tarball and extract that subfolder), give the user the path, and the removal order: uninstall first
(deletes its data), then remove the folder.
