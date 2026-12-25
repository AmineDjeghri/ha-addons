# Changelog

## 1.1.1.4

- Optional host ports for the Webapp, the API and the Alexa handler (off by default).

## 1.1.1.3

- `/media` is available to Hermes.

## 1.1.1.2

- The sidebar page is now the Webapp; the deprecated dashboard is no longer started.
- **Breaking:** `dashboard_username` and `dashboard_password` are removed. Enable the
  Webapp and set its sign-in in `config.yaml` (see the README).
- nginx is removed: ingress goes straight to the Webapp.
- **Breaking:** `env_vars` is removed. Put variables in `.env` in the add-on config folder.

## 1.1.1.1

- Sign in to the dashboard with `dashboard_username` and `dashboard_password`.
- Data and `~` moved to the add-on config folder; backups skip downloads and caches.

## 1.1.1

- Experimental add-on on the official Hermes Agent v1.1.1 image.
