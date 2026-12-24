"""Map add-on options to environment variables, then start the official image."""

import json
import os

ENTRYPOINT = "/opt/hermes/docker/entrypoint-dispatch.sh"


def environment(options, base):
    """User variables first; the add-on's own settings win."""
    env = dict(base)
    env.update({item["name"]: item["value"] for item in options.get("env_vars", [])})
    username = options.get("dashboard_username", "")
    password = options.get("dashboard_password", "")
    if not (username and password):
        # Without a login Hermes only admits a one-use link, which ingress cannot use.
        env["HERMES_DASHBOARD"] = "0"
        return env
    env.update(
        {
            "HERMES_DASHBOARD": "1",
            # Hermes turns its login on only for a non-loopback bind. No port is published.
            "HERMES_DASHBOARD_HOST": "0.0.0.0",
            "HERMES_DASHBOARD_PORT": "9119",
            "HERMES_DASHBOARD_BASIC_AUTH_USERNAME": username,
            "HERMES_DASHBOARD_BASIC_AUTH_PASSWORD": password,
        }
    )
    return env


def main():
    with open("/data/options.json", encoding="utf-8") as stream:
        options = json.load(stream)
    env = environment(options, os.environ)
    if env["HERMES_DASHBOARD"] == "0":
        print("Dashboard off: set dashboard_username and dashboard_password.", flush=True)
    # exec keeps PID 1, which the image's s6-overlay requires.
    os.execve(ENTRYPOINT, [ENTRYPOINT, "gateway", "run"], env)


if __name__ == "__main__":
    main()
