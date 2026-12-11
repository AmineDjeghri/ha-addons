# Changelog

For full upstream release notes see the [official Octo-Fiesta releases](https://github.com/V1ck3s/octo-fiesta/releases).

## dev-24f2a9b — 2026-12-11

- [fix: tag every artist of a downloaded track](https://github.com/V1ck3s/octo-fiesta/commit/27f85801cab6c975a04ba009297bbdfe14a2dbe5)
- [feat: pass the client address on to the Subsonic server](https://github.com/V1ck3s/octo-fiesta/commit/48d6dd91501457b20bf45cc325aca277cf9fab63)
- [feat: option to keep the streaming provider for admins](https://github.com/V1ck3s/octo-fiesta/commit/9210b3dded62b823c82c5de0a210068ad60124c5)
- [feat: option to download every album in full](https://github.com/V1ck3s/octo-fiesta/commit/3cfdd94418a6dc36e193b1279f1b87282ce687fd)
- [feat: find a playlist by pasting its link in search](https://github.com/V1ck3s/octo-fiesta/commit/929c23abe72fec8f916162bb45db8547c2aaf82f)
- [feat: keep provider metadata in memory for a while](https://github.com/V1ck3s/octo-fiesta/commit/5aac3290c7d47bb9eb30268c7ead8c7b7427bc4c)
- [fix: open a playlist curator without an error and show the real source](https://github.com/V1ck3s/octo-fiesta/commit/af93b27e424d3efc217a49d49792b6172f90834c)
- [fix: write the ISRC of tracks from a Deezer album](https://github.com/V1ck3s/octo-fiesta/commit/5ba98c7dc1097f625ca8acc7bd5fff6ef493c7a0)
- [feat: option to tag downloads with their MusicBrainz ids](https://github.com/V1ck3s/octo-fiesta/commit/1e0104d34c00d4782085885075543ec59bc2dd7e)
- [fix: rank SquidWTF Qobuz hi-res files so they are not downgraded](https://github.com/V1ck3s/octo-fiesta/commit/df16713edb6aee50a9654741cfe376ce42f1751c)
- [fix: remember across restarts that a track has no better quality](https://github.com/V1ck3s/octo-fiesta/commit/8782c0225b258f77ad12e13a8b17d9d4b915a0e5)
- [docs: list Rufin among Android clients](https://github.com/V1ck3s/octo-fiesta/commit/24f2a9be93b74491918a600f8abb2d502471c043)

[Compare e1f2ec5...24f2a9b](https://github.com/V1ck3s/octo-fiesta/compare/e1f2ec5...24f2a9b)

---

## dev-e1f2ec5 — 2026-12-10

- [fix: keep the old file in place until its quality upgrade is written](https://github.com/V1ck3s/octo-fiesta/commit/9b576a4855c555b2f03c4d13cc5ce55d4e073267)
- [feat: make external playlists findable in search (Deezer editorial ranking, ext- IDs, isExternal) (#377)](https://github.com/V1ck3s/octo-fiesta/commit/baed593e75eba626683b61e80a961232db236b8d)
- [fix(subsonic): serve download of an external song like stream (#372)](https://github.com/V1ck3s/octo-fiesta/commit/9cbbf748d6b610d827fe2f18767922e8ef501236)
- [fix: upgrade library tracks in place when storage mode is Cache](https://github.com/V1ck3s/octo-fiesta/commit/574faa3926bfa214fc0625211a34523d5863e83b)
- [fix: ignore edition labels when merging external tracks into a local album](https://github.com/V1ck3s/octo-fiesta/commit/3b38ed589b133060bfca1adea0b9fbc12f2c21a9)
- [fix: forward the star of an external song once it is in the library](https://github.com/V1ck3s/octo-fiesta/commit/144bd6e6e3fb3bd62a5adf6c08725430be12e643)
- [fix: compare SquidWTF Tidal quality upgrades with stored labels](https://github.com/V1ck3s/octo-fiesta/commit/d8e8b2c433153d5d34db044210995982a55f12bd)
- [docs: pass Qobuz app credentials through compose and warn about localhost](https://github.com/V1ck3s/octo-fiesta/commit/ed9da61bab7a515d01344c739c077bb0c33f95f6)
- [docs: add Rufin to compatible clients](https://github.com/V1ck3s/octo-fiesta/commit/d983f048e3bfcd05bc27959a5e180c394bb555e3)
- [fix: list an album once when the provider has the same release as the library](https://github.com/V1ck3s/octo-fiesta/commit/ddee895d305fbc5efb653dab614b7e50714c2358)
- [feat: choose whether starring external items also adds them to favorites](https://github.com/V1ck3s/octo-fiesta/commit/e1f2ec5ede48f49035c8b5dab558534d7126b84e)

[Compare fe01a58...e1f2ec5](https://github.com/V1ck3s/octo-fiesta/compare/fe01a58...e1f2ec5)

---

## dev-fe01a58 — 2026-11-24

- [fix: write downloads under a hidden name until they are tagged](https://github.com/V1ck3s/octo-fiesta/commit/291d0553913095e08d857104eea6880c9ef5a8d6)
- [fix: announce undownloaded tracks in the format they will stream in](https://github.com/V1ck3s/octo-fiesta/commit/fe01a582e9fa99aff68658177ab1707eeb82e7e2)

[Compare 04ef59e...fe01a58](https://github.com/V1ck3s/octo-fiesta/compare/04ef59e...fe01a58)

---

## dev-04ef59e — 2026-11-17

- [feat: stream tracks while they download](https://github.com/V1ck3s/octo-fiesta/commit/04ef59ebb14845dad6d646640686f1e8409c0b51)

[Compare 53be978...04ef59e](https://github.com/V1ck3s/octo-fiesta/compare/53be978...04ef59e)

---

## dev-53be978 — 2026-11-16

- [feat: resolve barcode searches to the album with that UPC](https://github.com/V1ck3s/octo-fiesta/commit/e00ad5321ed1e8418e6f0683917427ce40ce5d71)
- [fix: get the playing track's cover to the client quickly](https://github.com/V1ck3s/octo-fiesta/commit/53be9787d9688290d7f21b462232fd57da6ab165)

[Compare 6b81d67...53be978](https://github.com/V1ck3s/octo-fiesta/compare/6b81d67...53be978)

---

## dev-6b81d67 — 2026-11-15

- [feat: advertise octoFiesta OpenSubsonic extension](https://github.com/V1ck3s/octo-fiesta/commit/6f7d5a90e52d8082386fd8534a0d6909e2494fff)
- [fix: include required duration in album JSON](https://github.com/V1ck3s/octo-fiesta/commit/f179a1ae747e9f0cc61b6f879669f2ed60690346)
- [fix: return empty album/artist info for external ids](https://github.com/V1ck3s/octo-fiesta/commit/0ec87dd485c1531c0965d042b268ca8110922830)
- [feat: make mappings file path configurable](https://github.com/V1ck3s/octo-fiesta/commit/ee1ddedbaf349c8fdabf5ba86635c0bef49207b9)
- [fix: honor album download mode in cache storage mode](https://github.com/V1ck3s/octo-fiesta/commit/18f03fdf55adaca606972f8e0b137bcad9f0af2f)
- [feat: add Qobuz explicit support and richer download metadata](https://github.com/V1ck3s/octo-fiesta/commit/3e0e7ddfde8da44d68af6a4dfee44b6e91bf972c)
- [feat: add configurable concurrent downloads](https://github.com/V1ck3s/octo-fiesta/commit/65e4c714ba738511bb087db5aa45fec60d59fa77)
- [fix: distinguish unreachable Subsonic server from invalid credentials](https://github.com/V1ck3s/octo-fiesta/commit/6b81d6795fac5362fcd765127015dc5e84772f5f)

[Compare 7aab826...6b81d67](https://github.com/V1ck3s/octo-fiesta/compare/7aab826...6b81d67)

---

## dev-7aab826 — 2026-11-12

- [feat: match library tracks despite edition labels and featured artists](https://github.com/V1ck3s/octo-fiesta/commit/7aab826f13830dd8c5518c1a895666efd88394af)

[Compare 3ef19f6...7aab826](https://github.com/V1ck3s/octo-fiesta/compare/3ef19f6...7aab826)

---

## dev-3ef19f6 — 2026-11-01

- [docs: add NaviBeat to desktop and Android clients](https://github.com/V1ck3s/octo-fiesta/commit/2fd8c84fa8e81790ae4557aaa5bdf38f98b93a02)
- [docs: add Navis to compatible clients](https://github.com/V1ck3s/octo-fiesta/commit/3ef19f6cd716e212ae65943169499ccbdcdc8a1a)

[Compare 609cd1d...3ef19f6](https://github.com/V1ck3s/octo-fiesta/compare/609cd1d...3ef19f6)

---

## dev-609cd1d — 2026-10-27

- [fix: do not advertise unsupported playbackReport for external songs](https://github.com/V1ck3s/octo-fiesta/commit/e8ade4eca98e5637829f001eee81881d7614ec36)
- [docs: add NaviBeat to compatible clients](https://github.com/V1ck3s/octo-fiesta/commit/609cd1d6fe203b297c1d48c6b0bb4e73f2d7b66a)

[Compare f582363...609cd1d](https://github.com/V1ck3s/octo-fiesta/compare/f582363...609cd1d)

---

## dev-f582363 — 2026-10-26

- [fix: report mp3/128 instead of "Remote"/0 for undownloaded external songs](https://github.com/V1ck3s/octo-fiesta/commit/f58236314169f22b2edad42214941df74cf538c1)

[Compare b2ee721...f582363](https://github.com/V1ck3s/octo-fiesta/compare/b2ee721...f582363)

---

