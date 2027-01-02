# Changelog

For full upstream release notes see the [official Hermes Agent releases](https://github.com/NousResearch/hermes-agent/releases).

## 1.1.3 — 2027-01-02

### Hermes Agent v1.1.3

**Release Date:** January 1, 2027

> Patch release. This tag rolls up the 1,691 PRs merged since v1.1.2 into a stable release for every channel: the desktop apps (macOS .dmg/.zip, Windows installers, Linux AppImages), the Microsoft Store app, the CLI, Docker and Hermes Cloud. Full curated notes for this window ship with v1.2.0.

<!-- HERMES_BUILDS_TABLE -->

#### Desktop downloads

| Platform | Installer |
|---|---|
| macOS · Apple Silicon | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.3/HermesBundled-1.1.3-mac-arm64.dmg) |
| Windows · Universal | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.3/HermesBundled-2027.17.3446.0-win.msixbundle) |
| Windows · x64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.3/HermesBundled-1.1.3-win-x64.msixbundle) |
| Windows · ARM64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.3/HermesBundled-1.1.3-win-arm64.msixbundle) |
| Linux · x64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.3/HermesBundled-1.1.3-linux-x86_64.AppImage) |
| Linux · ARM64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.3/HermesBundled-1.1.3-linux-arm64.AppImage) |

<!-- /HERMES_BUILDS_TABLE -->

#### Highlights

- **Add ready-made agents from the new Agents tab in the Marketplace.** Browse 13 agents, such as a study coach, an inbox manager or a game studio, and add one in a click. Each is your own separate copy with its own chats and settings. Routines arrive paused, your model key is copied only if you choose to, and updates show what changes first. ([#178486](https://github.com/NousResearch/hermes-agent/pull/178486))
- **Speech-to-text now runs on your own computer by default.** The new engine, TinyASR, detects 75 languages and downloads only the model your language needs (about 35 MB). Setups that Hermes had pointed at the Nous subscription by itself move over too; a speech engine you picked yourself stays. ([#180057](https://github.com/NousResearch/hermes-agent/pull/180057), [#181372](https://github.com/NousResearch/hermes-agent/pull/181372))
- **Create a routine by typing what should happen and when.** ([#180614](https://github.com/NousResearch/hermes-agent/pull/180614))
- **Keep favorites, collections and saved searches in the Library.** ([#179949](https://github.com/NousResearch/hermes-agent/pull/179949))
- **Sign in through popups and open new tabs in the in-app Browser.** ([#179692](https://github.com/NousResearch/hermes-agent/pull/179692))

#### About this release

Measured at commit `2973acab88a1`, the window since v1.1.2 contains **6,212 non-merge commits** across **8,577 changed files** (+579,095 / −110,029), **1,691 merged PRs** and **1,715 closed issues**.

Also in the window: a Mail page in Desktop and `/mail` in the CLI and TUI; dictation that fills the message bar with the waveform, Stop and Send; an Inbox that shows each routine once, with unread filtering and archive; a button to choose a model for one chat; math shown as symbols in the terminal; macOS updates that download only the changed parts; faster plugin installs; and voice notes that keep working after OpenAI shuts down whisper-1 in February.

**Full curated release notes for this window ship with v1.2.0**, covering everything since v1.1.0, including highlights and contributor credits.

**Known issue:** with the same chat open in two windows, a message sent from the other window can appear below your newer one for a moment, or its reply can show twice for a few seconds. It corrects itself and nothing is lost. Fixed for the next release. ([#181633](https://github.com/NousResearch/hermes-agent/pull/181633))

#### Updating

- **CLI:** Run `hermes update` or re-run the installer.
- **Docker / Hermes Cloud:** Pull `nousresearch/hermes-agent:stable` (or `:latest`) and recreate the container.
- **Desktop:** Use the in-app updater or download a build above. Microsoft Store installs update through the Store.

**Full Changelog:** [v1.1.2...v1.1.3](https://github.com/NousResearch/hermes-agent/compare/v1.1.2...v1.1.3)

> [!NOTE]
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 1/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 3/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 4/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 6/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 7/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 8/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 9/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / Python tests / e2e (2/5)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/53176948268); accepted at publish)

[Hermes Agent v1.1.3 release](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.3)

## 1.1.2 — 2026-12-28

### Hermes Agent v1.1.2

**Release Date:** December 27, 2026

> Patch release. This tag rolls up the 343 PRs merged since v1.1.1 into a stable release for every channel: the desktop apps (macOS .dmg/.zip, Windows installers, Linux AppImages), the Microsoft Store app, the CLI, Docker and Hermes Cloud. Full curated notes for this window ship with v1.2.0.

<!-- HERMES_BUILDS_TABLE -->

#### Desktop downloads

| Platform | Installer |
|---|---|
| macOS · Apple Silicon | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.2/HermesBundled-1.1.2-mac-arm64.dmg) |
| Windows · Universal | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.2/HermesBundled-2026.8665.2170.0-win.msixbundle) |
| Windows · x64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.2/HermesBundled-1.1.2-win-x64.msixbundle) |
| Windows · ARM64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.2/HermesBundled-1.1.2-win-arm64.msixbundle) |
| Linux · x64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.2/HermesBundled-1.1.2-linux-x86_64.AppImage) |
| Linux · ARM64 | [Download](https://hermes-assets.nousresearch.com/releases/tag/rc.1-v1.1.2/HermesBundled-1.1.2-linux-arm64.AppImage) |

<!-- /HERMES_BUILDS_TABLE -->

#### New: an offer to repeat a finished task

After a task that makes sense to repeat, Hermes can show one card offering to run it on a schedule. Nothing is saved unless you allow it, a chat gets at most one offer, and typing your next message dismisses the card.

This is a trial. Only new installs that share usage metrics take part, and half of them see the offer. Existing installs and messaging apps do not. ([#176049](https://github.com/NousResearch/hermes-agent/pull/176049), [#176381](https://github.com/NousResearch/hermes-agent/pull/176381), [#176407](https://github.com/NousResearch/hermes-agent/pull/176407))

#### About this release

Measured at commit `d8778557d325`, the window since v1.1.1 contains **1,128 non-merge commits** across **2,583 changed files** (+144,361 / −38,416), **343 merged PRs** and **169 closed issues**.

Also in the window: version history for files in Desktop with preview, compare and restore; Show in Explorer on files the agent displays; group chats across machines with no setup; saved SSH machines on Windows hosts; a review dialog for pending memory changes; the change drawn on approval cards for guarded file writes; wrapped long lines in text and Markdown previews; a finished badge that shows sooner for bots on other machines; an opt-in fallback when a Nous plan limit is hit; many speed improvements for long chats, chat switching and busy gateways; and a large batch of new plugin-catalog entries.

**Full curated release notes for this window ship with v1.2.0**, covering everything since v1.1.0, including highlights and contributor credits.

**Known issue:** in the browser version, a chat from another machine opened in its own window also connects back to the Hermes that served it. The chat works. Fixed for the next release. ([#177635](https://github.com/NousResearch/hermes-agent/pull/177635))

#### Updating

- **CLI:** Run `hermes update` or re-run the installer.
- **Docker / Hermes Cloud:** Pull `nousresearch/hermes-agent:stable` (or `:latest`) and recreate the container.
- **Desktop:** Use the in-app updater or download a build above. Microsoft Store installs update through the Store.

**Full Changelog:** [v1.1.1...v1.1.2](https://github.com/NousResearch/hermes-agent/compare/v1.1.1...v1.1.2)

> [!NOTE]
> Published with auto-waived test: `Full CI pipeline / Desktop core E2E / Desktop core E2E (Linux, 9/10)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/52203520727); accepted at publish)
> Published with auto-waived test: `Full CI pipeline / OS-specific tests / Windows install + update E2E / Windows install.ps1 + hermes update E2E (test_upgrade_over_old_gateway.py 1/2 elevated)` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/52203520727); accepted at publish)
> Published with auto-waived test: `Install and update E2E / windows: installer-script+desktop -> open-app-update (HEAD -> NEXT) / e2e` (failed in [the release run](https://github.com/NousResearch/hermes-agent/actions/runs/52203520727); accepted at publish)

[Hermes Agent v1.1.2 release](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2)

## 1.1.1.7

- No longer marked experimental.

## 1.1.1.6

- `uv` and `chromium` are on `PATH`.

## 1.1.1.5

- Only the Webapp has an optional host port.
- Add-on icon and logo.

## 1.1.1.4

- Optional host ports for the Webapp, the API and the Alexa handler (off by default).

## 1.1.1.3

- `/media` is available to Hermes.

## 1.1.1.2

- The sidebar page is now the Webapp; the deprecated dashboard is no longer started.
- Sign-in and variables are set in `config.yaml` and `.env`; the add-on has no options.

## 1.1.1.1

- Data and `~` are in the add-on config folder; backups skip downloads and caches.

## 1.1.1

- Experimental add-on on the official Hermes Agent v1.1.1 image.
- [Hermes Agent v1.1.1 release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.1)
