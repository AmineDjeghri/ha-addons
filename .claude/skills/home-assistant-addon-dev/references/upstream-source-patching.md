# Patching an upstream checkout from an add-on (source patcher)

For add-ons that clone a user-selected upstream (e.g. Hermes) and rewrite a file in it at startup so the
upstream CLI works under the add-on's own supervisor. Every step below prevents a failure that review or the
updater will otherwise find.

## Procedure

1. **Read the installed upstream path end to end** — the whole command function and every branch after your
   insertion point, not only the branch you expect to reach. The failing precondition is usually followed by a
   fall-through (manual stop/start, foreground run) that is worse than the original error.
2. **Patch the failing branch of one verb, not a probe.** Insert inside the real `except`/error branch of that
   verb, call the upstream helper that already encodes the safe behaviour (e.g. an external-supervisor hand-back),
   and otherwise let the original error stand. Returning early from a dispatcher ("no slot, so return False")
   sends execution into the generic path and can start a competing process during the supervisor's respawn gap.
3. **Gate on the full contract, not the anchor.** Check that every definition the inserted code imports or
   calls exists, across every file involved. An anchor also matches older releases that lack the helper, where
   the fall-through directly stops/starts the process. Missing contract: warn and leave the file alone.
4. **Anchor regex hygiene.** `re.subn(..., count=1, flags=re.MULTILINE)` with `^([ \t]*)` for the indent (`\s*`
   swallows preceding blank lines), an idempotence marker, and a warning on drift. Python-only patches must never
   set the web-rebuild flag.
5. **Cover every update mode.**
   - *Official channel*: the updater restores patched files by re-running the patcher on pristine copies of the
     listed paths only. Any extra file the patcher READS (contract files) must be copied as read-only context, or
     the copy is never patched, differs from the checkout, and the update is held. Add the patched file to the
     restore list.
   - *Explicit ref / custom origin*: these update with `git stash` / `git pull --ff-only` / `git stash pop` with
     the pop failure ignored, so a patched file conflicts when upstream edits near the anchor. Skip the patch in
     that mode (an env var the launcher sets from the same condition the update branch uses) rather than leave
     conflict markers in Python.
6. **Tests.**
   - Fixture = the verbatim upstream function; fake the modules it imports; assert the three outcomes (hand-back
     taken, original error kept with no fall-through, other verbs untouched).
   - Apply the patcher to a copy of the real installed upstream files, `py_compile`, and diff: one insertion.
   - One case per missing contract file/definition.
   - Real git: bare origin + clone, run the exact stash/pull/pop commands; assert conflict markers WITHOUT the skip
     and a clean compilable tree WITH it. Invert an assertion once to prove the test depends on the skip/fix.
   - Restore test: patch, then run the updater's restore function; it must return True and leave a clean tree.
   - Pin the repo's patcher in tests that call the updater: the updater prefers an installed
     `/usr/local/bin/<patcher>`, and a host with an older copy makes a correct change look broken.
7. **State what is unproven**: no live run, stubs instead of the real command function, non-default-profile pid
   resolution (it follows the child's home).

## Tooling pitfall

Shell commands and `execute_code` scripts whose text embeds a gateway lifecycle command are blocked while the
agent runs inside that gateway. Edit files with the patch/write_file tools and run tests from the terminal
instead of writing patch scripts that contain such strings.
