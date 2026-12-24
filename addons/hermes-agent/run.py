"""Map add-on options to environment variables, then start the official image."""

import json
import os

ENTRYPOINT = "/opt/hermes/docker/entrypoint-dispatch.sh"


def environment(options, base):
    """User variables first; the add-on's own settings win."""
    env = dict(base)
    env.update({item["name"]: item["value"] for item in options.get("env_vars", [])})
    env.update(
        {
            # /data persists and is in Home Assistant backups.
            "HERMES_HOME": "/data/hermes",
            "HERMES_WRITE_SAFE_ROOT": "/data/hermes",
            # Loopback only: ingress is the sole way in, behind Home Assistant's login.
            "HERMES_DASHBOARD": "1",
            "HERMES_DASHBOARD_HOST": "127.0.0.1",
            "HERMES_DASHBOARD_PORT": "9119",
        }
    )
    return env


def main():
    with open("/data/options.json", encoding="utf-8") as stream:
        options = json.load(stream)
    # exec keeps PID 1, which the image's s6-overlay requires.
    os.execve(ENTRYPOINT, [ENTRYPOINT, "gateway", "run"], environment(options, os.environ))


if __name__ == "__main__":
    main()
