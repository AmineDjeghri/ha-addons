# Wrapping an official image

## Design
- Dockerfile is `FROM <official>:<tag>` + `CMD`; keep the image's entrypoint (`init: false`).
- `ingress_port` is the app's web port; settings stay in the app's config files, no add-on options.
- Mount storage where the image expects it (`app_config`, `path: <data dir>`).
- Ingress connects from `172.30.32.2`: add it to the app's trusted proxies (Hermes: `dashboard.trusted_proxies`).
- Images may run non-root: check mapped folders are writable by that UID.
- Other add-ons reach it at `<repo>-<slug>:<port>`; host ports default to `null`.

## Backups
- Keep rebuildable files (installs, caches) in `backup_exclude`.
- Patterns match from the right: anchor top-level folders as `*_<slug>/<dir>`.
- A locally built image is included in every backup.

## Testing without Docker
Test ingress from a non-loopback IP (loopback is often trusted). State that the image build and restore are unverified.
