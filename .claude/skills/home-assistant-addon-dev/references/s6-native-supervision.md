# Letting an upstream app's own CLI drive processes the add-on starts (s6)

When an app expects s6 slots (e.g. Hermes: `/run/hermes-service/gateway-<profile>`) and the add-on runs a
custom supervisor, register real slots instead of patching the app or keeping parallel supervisor code.

## Procedure

1. Read the app's service-manager code: scandir, slot naming function, which calls lifecycle verbs make, and its
   slot renderer. Lifecycle verbs usually need only a directory of the right name; the stock renderer may assume
   the vendor image (a service user, fixed data dir), so write your own `run`, `finish`, `log/run`.
2. Start a nested `s6-svscan` on the scandir from `run.sh`; build each slot in a dot-prefixed dir, `mv` it into
   place, `s6-svscanctl -a`, then `s6-svok` / `s6-svwait -u`. s6 replaces restart loops, PID tracking and log pipes.
3. Slot scripts carry credentials: create them under `umask 077`, quote values with `printf %q`.
4. Compute each slot name by asking the app for each profile's home, never from the add-on's profile label. Homes
   outside `<root>/profiles/<name>` can all resolve to `default`; give a doubly-claimed name to nobody, or a
   `stop` from one profile hits another's process.
5. `finish`: mirror the app's exit-code verdicts (125 = stay down) and signal the process group (`$4`), guarded
   by `$4 > 1`.
   Before trusting a restart (`s6-svc -t`), read what the app exits with on an unplanned vs planned SIGTERM:
   exit 0 means stay down. `-t` does not start a down slot, so restart can report success with nothing running.
   A registration function called as `if ! f` runs with `set -e` off: chain each step with `|| return 1` so a
   half-written slot is never published.
6. Shutdown: `s6-svc -d` all, `s6-svwait -D -t <inside HA stop window>`, `s6-svc -k` stragglers, `s6-svscanctl -t`.
7. List behaviour changes for review: restart policy, detached subprocesses no longer reaped, log paths, and
   app commands that register their own (possibly unrunnable) slots, e.g. profile creation.

## Testing without Docker

A container with s6-overlay has `/command/s6-svscan`: run the slot library against a temporary scandir with a
stand-in process (env and permissions, log output, crash restart, stay-down codes, shutdown), and drive it with
the app's own service-manager class pointed at that scandir. Skip those tests where s6 is absent. A stand-in
does not prove how the real app exits on restart; report that and the image build as unverified.
