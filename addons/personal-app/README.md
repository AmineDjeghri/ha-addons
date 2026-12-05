<h1>Personal App</h1>

[![python](https://img.shields.io/badge/python-3.14-blue?logo=python)](https://www.python.org/downloads/)
[![Debian](https://img.shields.io/badge/Debian-A81D33?logo=debian&logoColor=fff)](https://www.debian.org/)
[![macOS](https://img.shields.io/badge/macOS-000000?logo=apple&logoColor=F0F0F0)](#)

[![NiceGUI](https://img.shields.io/badge/NiceGUI-526CFE?logo=nicegui&logoColor=fff)](#)
[![FastAPI](https://img.shields.io/badge/FastAPI-009485.svg?logo=fastapi&logoColor=white)](#)

[![Style: Ruff](https://img.shields.io/badge/style-ruff-41B5BE?style=flat)](https://github.com/charliermarsh/ruff)
[![ProperDocs](https://img.shields.io/badge/ProperDocs-526CFE?logo=materialformkdocs&logoColor=fff)](#)
[![mkdocs-material](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/juftin/mkdocs-material/66d65cf/src/templates/assets/images/badge.json)]()
[![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=fff)](#)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=github-actions&logoColor=white)](#)

<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/palette/macchiato.png" width="400" alt="Catppuccin Macchiato palette" />
# Home Assistant Addon

## 1. Installation in Home Assistant

1. Add this addon repository to Home Assistant (`https://github.com/aminedjeghri/ha-addons`)
2. Install the "Personal App" addon
3. Configure your settings (see below)
4. Start the addon
5. Open the Web UI from the addon page

## 2. Installation in a local environment

This project is a monorepo containing two main packages:

- `frontend`: A [NiceGUI](https://nicegui.io/) application.
- `backend`: A [FastAPI](https://fastapi.tiangolo.com/) application that serves the AI models and business logic.

The project uses `uv` as a package manager and is configured as a workspace, so dependencies for both packages can be installed with a single command.

### 2.1. Local Prerequisites

- Ubuntu 22.04 or macOS
- UV & python (`just install-uv`, then `just install-dev`)
- Create a ``.env`` file *(take a look at the ``.env.example`` file)*

### 2.2 ⚙️ Steps for Installation

This project uses a [`justfile`](https://just.systems/man/en/installation.html) (install `just` first) to simplify the installation and execution process.

#### Running the Application

Once installed (either locally or via Docker), you can run the services.

- **Run Everything:**
  `just run` starts the backend and the frontend together.

- **Run Services Individually:**
    - **Run Backend:** `just run-backend`
    - **Run Frontend:** `just run-frontend`

You can then access:

- Frontend (NiceGUI): [http://localhost:8080](http://localhost:8080) (or the configured port)
- Backend (FastAPI): [http://localhost:8000](http://localhost:8000) (or the configured port). Docs [http://localhost:8000/docs](http://localhost:8000/docs)

## 3. Contributing

Check [CONTRIBUTING.md](CONTRIBUTING.md) and the [developer guide](docs/developer/1.setup.md) for more information.

## 4. Exposure & blocked URLs

**LAN-only — do not publish.** This add-on has **no authentication anywhere**, so every path
is a must-never-be-public:

| Path                                              | Why                                                                                                                                                            |
| ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `:8080/`, `/media/*`, `/static/*`, `/_nicegui/*`  | Unauthenticated UI + websocket; the page exposes host metrics                                                                                                  |
| `:8000/docs`, `:8000/openapi.json`, `:8000/api/*` | FastAPI docs and API are open, and CORS is `*` **with credentials**. Port 8000 is not published to the host, but any co-resident add-on container can reach it |
| `/robots.txt`                                     | `Disallow:` (empty) — explicitly invites crawlers                                                                                                              |

`SESSION_SECRET` also falls back to `change_this_secret` when unset — set it if you ever
expose this beyond a trusted network.
