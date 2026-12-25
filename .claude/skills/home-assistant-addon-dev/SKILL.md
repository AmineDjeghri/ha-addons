---
name: home-assistant-addon-dev
description: Workflow for developing, packaging, and deploying Home Assistant add-ons in this repo — architecture principles, versioning patterns, and where to find per-add-on deep dives.
metadata:
  hermes:
    origin: repo:ha-addons
---

# Home Assistant Add-on Development

Governs the creation and maintenance of add-ons in this repo. Repo-wide conventions (branching,
CI scope, git identity, versioning-by-type, secrets pragmas) live in the root `AGENTS.md` — that
file is canonical; this skill holds the deeper architecture/packaging knowledge and defers to it
whenever the two could drift.

## Trigger Conditions
- Creating a new add-on, or adding a service/API to an existing one.
- Deciding which upstream-tracking pattern an add-on should use (see `references/versioning-patterns.md`).
- Deciding where an add-on's data should live, or removing a `map:` entry (see
  `references/addon-capability-hygiene.md`).
- Setting up or debugging a per-add-on CI build/smoke gate (see `references/addon-ci-build-gate.md`).
- Reviewing an add-on before exposing it to the internet (see `references/exposure-review-checklist.md`).
- Working on a specific add-on with its own deep-dive skill: `aiostreams-addon-dev`,
  `octo-fiesta-addon-dev`. `mediaflow-proxy-light`
  deliberately has none — its add-on-specific detail (option surface and which paths answer
  without credentials) lives in its own README.

## Core Architecture Principles

- **Modular monolith over a swarm of small add-ons.** Prefer one "hub" API (FastAPI + routers) to
  minimize DevOps overhead, unless the workload genuinely needs its own container (see "batch jobs"
  below).
- **Disposable containers, `/data` is truth.** Treat the container filesystem as ephemeral; all
  runtime state lives in `/data/<addon>`.
- **Mount taxonomy** — pick the mount by what the data actually is, not by habit:
  - `/data` — the add-on's private, always-present volume. Included in snapshots, **deleted on
    uninstall**. Home for state: DB, cache, credentials.
  - `addon_config` (mounted at `/config` inside the container, backed by
    `/addon_configs/<repo>_<slug>` on the host — see `references/haos-app-config-paths.md` for the
    host-vs-container naming split) — for files a human provides or inspects (user config, a
    browsable DB/log). User-writable, so hand edits can corrupt a live database; home app data here only as a
    stated trade-off (browsable, copyable, the path an upstream image expects).
  - `homeassistant_config` — HA's own config tree (`secrets.yaml`, `.storage`). Read-only when an
    add-on must consume it; never a place to write add-on state.
  - `share` / `media` — cross-add-on data.
  - Every mount is an exposure path — declare only what's needed, and re-verify against the actual
    artefact on disk before keeping or dropping one (`references/addon-capability-hygiene.md`).
  - `map:` is read by the Supervisor at container **creation** — a mount change needs a
    reinstall, not a restart.
- **Persistence via `HOME`.** Docker containers are ephemeral by default; never rely on `/root`.
  Set `ENV HOME=/data/<addon>` (or `/config`) in the Dockerfile so pip user-site packages, `gh`
  auth, and tool configs land on a persistent volume. Give each add-on its own `HOME` subdir to
  avoid lock contention between containers.
- **Share data, never venvs.** In multi-container add-on pairs, share persistent *data* between
  containers — never Python venvs or checkouts. Shared venvs couple independent update lifecycles
  and break when the same directory is mounted at a different path in each container.
- **Batch jobs go where the files are.** A job touching `/media` belongs in a container with
  `map: media:rw` (local-disk I/O); the host only sees HAOS `/media` over a network share.
  Long-running services and one-shot batch CLIs should not share a container — a multi-minute job
  must not compete with a service that restarts on every update.

## Versioning & Upstream Tracking

Decision framework and mechanics (image-pinned, PyPI-tracked, nightly-tracked, release-binary-tracked):
`references/versioning-patterns.md`. The *rule* for which type an add-on is and who owns the bump
files is in the root `AGENTS.md` — don't restate it here, link to it.

## Development Workflow

1. **Local development:** build the API outside HA first.
2. **Scaffolding** (mirror an existing add-on, e.g. `live-tv`):
   - `config.yaml`: metadata, ports, options + matching schema (1:1 — the Supervisor UI cannot
     save an option missing from the schema). Options the app cannot start without must NOT be
     optional (`str`, not `str?`) — an optional field that's actually required lets the UI save an
     empty value and the container dies at boot.
   - `Dockerfile`: base image + deps + `bashio` (already present on HA base images — only install
     it when tracking a foreign upstream base).
   - `run.sh` (or a language-native bootstrap for a distroless upstream image — no bashio, no
     shell; read `/data/options.json` directly, `spawn` the app, forward signals since the
     bootstrap is PID 1): bridge options to env vars and launch the app.
3. **Shipping:** branch from `main`, get explicit approval before `git commit` and again before
   `git push` (see the repo-conventions skill for the general PR flow), open the PR with `gh pr
   create` (title = conventional commit, squash-merge uses it as the commit message), merge to
   `main`.
4. **Releasing:** bump `version` in `config.yaml`; no update banner appears if it is unchanged, even when
   `map:` or options did change. The new string must also sort as newer: HA's update entity orders versions
   with AwesomeVersion, which reads a hyphen suffix (`1.2.3-1`) as older than `1.2.3`, so no update is
   offered. For own fixes on an upstream version add a fourth segment (`1.2.3.1`), only where `AGENTS.md`
   allows it.

## Pitfalls

- **Don't mirror an app setting as an add-on option.** If the app reads it from its own config file, leave it
  there: two places for one setting confuse the user. Removing a shipped option is a breaking change; note it
  in the CHANGELOG.
- **Explain add-on choices in plain terms**: what the user has to do, what you will do, and where each file lives
  on both the host and container side (`/data` and the app's data folder are easy to confuse).
- **Keep an add-on README short and task-ordered** (Setup steps, Files/paths, Backups, Version). Leave out
  design rationale, "not included" lists and test checklists, because the user reads it to install and
  configure. For each value in a config snippet, say whether the installer chooses it or keeps it as is (a fixed
  Supervisor address looks machine-specific otherwise).
- **README option docs are a table** with `Option | Required | Default | Why` columns; the user wants to see
  at a glance which options are mandatory and why each exists.
- **`run.sh` is committed as `100644`**, made executable by the Dockerfile
  (`COPY run.sh /` + `RUN chmod a+x /run.sh` + `ENTRYPOINT`) — never `chmod +x` it in git (causes
  mode-noise diffs). If `git status` shows every file modified, run
  `git config core.fileMode false`.
- **Declare API/mount permissions explicitly** — they default to OFF and fail at runtime, not at
  save time: `homeassistant_api: true` (else 401 from `http://supervisor/core/api/*`),
  `hassio_api: true` + `hassio_role` (else 403 from the supervisor API, only `/info` works
  without it).
- **Home Assistant 2026 build changes.** Since Supervisor 2026.04 `BUILD_FROM` is no longer passed
  by default: give `ARG BUILD_FROM=<image>` a default (a multi-arch `ghcr.io/home-assistant/base`
  or `base-debian`, or the same upstream image `build.json` names) or use a fixed `FROM`. A default
  that duplicates a *version-pinned* image is a second pin: let the bump job rewrite both. A
  separate `build.json`/`build.yaml` is deprecated (still read, with a warning); the replacement
  is `FROM`, `ARG` and `LABEL` in the Dockerfile. `arch:` supports `amd64` and `aarch64`;
  `armv7`, `armhf` and `i386` are deprecated. From Supervisor 2026.12 new installs drop the
  `NET_RAW`, `MKNOD`, `AUDIT_WRITE` and `SETFCAP` capabilities unless listed under `privileged:`;
  an add-on that does mDNS/SSDP discovery without `host_network: true` must be tested without the
  multicast plugin (disabled for all installs from 2027.02). `init: false` stays correct on HA
  base images. Check the contributors.home-assistant.io apps reference rather than memory: it
  moved from developers.home-assistant.io.
- **`map:` changes need a reinstall; `run.sh` changes need an image rebuild.** A plain restart
  applies neither.
- **detect-secrets flags option *keywords*, not just values** — a schema line like
  `some_password: str?` trips "Secret Keyword" even with an empty default. Fix with an inline
  `# pragma: allowlist secret` on that exact line only (not on unrelated defaults).
- **Use the upstream app's native mechanisms before adding add-on code.** The user wants a thin add-on: no
  parallel supervisor, logger or source patch when the app already drives a standard one, because each duplicate
  breaks on upstream changes. Check for an official upstream image and wrap it before building your own, and keep
  rebuildable files out of backed-up mounts: `references/thin-wrapper-and-backups.md`. For process lifecycle see
  `references/s6-native-supervision.md`. When asked whether a change is over-engineered, compare it with the
  repo's simplest wrapper add-ons, not only with the code it replaces.
- **Answering review feedback on an add-on PR.** Map every point to a diff hunk and a test that fails without the
  fix, and read the whole path past the change (fall-throughs, older upstream versions, updater restore) before
  reporting it done; the user expects that mistake check unprompted. When the design changes, rewrite the PR
  description with the push and keep the reply brief, naming what is unverified.
- **Patching an upstream checkout from the add-on (source patcher), when nothing native fits.** Patch the narrowest dispatch point, not
  shared detection (one verb in one function, not a global "am I under s6" probe): global changes alter every
  other command and invite supervisor races. Anchor on a regex, warn and leave the file alone on drift, keep it
  idempotent with a marker, and register the file in the update-restore path list so source updates can revert
  it. Test against a copy of the real installed upstream file (patch, `py_compile`), not only a trimmed snippet,
  and read the upstream version actually installed. When the add-on supervises processes itself, keep that
  supervisor the only thing that respawns them. Full procedure (error-branch insertion, contract gating, both
  update modes, tests): `references/upstream-source-patching.md`.
- **CI only runs where a workflow's `paths:` says so.** There is no repo-wide CI (see
  `AGENTS.md`); each add-on needs its own workflow (`references/addon-ci-build-gate.md`) or relies
  on manual review. Path-filter and multi-job-push
  pitfalls that make automation silently stop working: `references/ci-automation-pitfalls.md`.

## Linked Files

- `references/versioning-patterns.md` — upstream-tracking patterns (image-pinned, PyPI-tracked,
  nightly/dev-branch SHA-tracked, release-binary-tracked) with the Dockerfile/workflow shape for each.
- `references/addon-capability-hygiene.md` — evidence procedure for adding or removing a `map:` entry.
- `references/haos-app-config-paths.md` — the host-vs-container config-path naming split
  (`app_configs`/`addon_configs`) and why a host-side path silently resolves to nothing in-container.
- `references/upstream-source-patching.md` — procedure for patching an upstream checkout at startup: patch
  point, contract gating, restore/update-mode handling, tests.
- `references/s6-native-supervision.md` — registering s6 slots so the app's own lifecycle commands work,
  naming hazards, and testing on real s6 without Docker.
- `references/thin-wrapper-and-backups.md` — wrapping an official image, ingress without a proxy, storage layout,
  image size in backups, auditing backup size.
- `references/addon-ci-build-gate.md` — per-add-on CI build + smoke-test workflow shape, including
  the mandatory fake-Supervisor-API pattern for bashio add-ons.
- `references/ci-automation-pitfalls.md` — why upstream-bump jobs silently stop pushing, and why
  Renovate rebases can fire unrelated add-ons' workflows.
- `references/exposure-review-checklist.md` — probing an add-on's real auth matrix before exposing
  it, plus a generic edge-exposure checklist.
- `templates/config.yaml`, `templates/Dockerfile` — from-scratch add-on boilerplate.
- `templates/gitattributes-lf-normalize` — starter `.gitattributes` to stop whole-file diffs from
  CRLF/LF mismatches.
