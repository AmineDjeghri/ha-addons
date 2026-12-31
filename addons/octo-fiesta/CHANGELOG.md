# Changelog

For full upstream release notes see the [official Octo-Fiesta releases](https://github.com/V1ck3s/octo-fiesta/releases).

## dev-c28b0b3 — 2026-12-31

- [fix(netease): give downloaded files a dotted extension](https://github.com/AmineDjeghri/octo-fiesta/commit/7e029a0e9c44cdbdc715ef5f2c334b0dcd63c02e)
- [Merge pull request #2 from AmineDjeghri/fix/netease-extension](https://github.com/AmineDjeghri/octo-fiesta/commit/c28b0b3e97c04f8da4f448b719052bf8e57dc972)

[Compare f5a7c24...c28b0b3](https://github.com/AmineDjeghri/octo-fiesta/compare/f5a7c24...c28b0b3)

---

## dev-f5a7c24 — 2026-12-31

- [fix(netease): show search covers and try mp3 in the startup check](https://github.com/AmineDjeghri/octo-fiesta/commit/851b0448011e56a46e8f895c009e00128a317edf)
- [Merge pull request #1 from AmineDjeghri/fix/netease-covers-validator](https://github.com/AmineDjeghri/octo-fiesta/commit/f5a7c2474567a9b5fbf24f1006035e4855f7664d)

[Compare 0e44049...f5a7c24](https://github.com/AmineDjeghri/octo-fiesta/compare/0e44049...f5a7c24)

---

## dev-0e44049 — 2026-12-31

- [feat: add a NetEase Cloud Music provider via ncm.squid.wtf](https://github.com/AmineDjeghri/octo-fiesta/commit/0e44049b0b39669f5a0c80037fbd1915184430d9)

[Compare f791d28...0e44049](https://github.com/AmineDjeghri/octo-fiesta/compare/f791d28...0e44049)

---

## dev-f791d28 — 2026-12-31

- [fix(deezer): keep the album release type on individual tracks (#402)](https://github.com/V1ck3s/octo-fiesta/commit/103e3d3cd7fa1738ea1b0a2dab5033d7bc1eb983)
- [fix(cors): handle browser preflights before Subsonic authentication (#399)](https://github.com/V1ck3s/octo-fiesta/commit/84ef881d989435a87274a561a84f029c2fb082a5)
- [fix(getArtist): preserve library album metadata on provider artist pages (#400)](https://github.com/V1ck3s/octo-fiesta/commit/196e9d174747ad45ec1784e2e60e27d4ddd83830)
- [fix(search): match local song titles consistently with album tracks (#401)](https://github.com/V1ck3s/octo-fiesta/commit/4009f0aa4ee659ac394128191a4d9f4075c74bea)
- [fix(search): stop repeating provider results on later search3 pages (#404)](https://github.com/V1ck3s/octo-fiesta/commit/bc6ae6afed1a63baac9a7eefeec9b2ad10ab2bc6)
- [fix(proxy): preserve partial responses and Content-Range on forwarded requests (#403)](https://github.com/V1ck3s/octo-fiesta/commit/f791d289a6d412c18a2390296cc91be3b68e6e6a)

[Compare abef519...f791d28](https://github.com/V1ck3s/octo-fiesta/compare/abef519...f791d28)

---

## dev-abef519 — 2026-12-20

- [fix(youtube): renew the visitor when YouTube rejects it (#388)](https://github.com/V1ck3s/octo-fiesta/commit/abef519dcddc0c959b4241fcb11e4494c7b3012b)

[Compare 49695b4...abef519](https://github.com/V1ck3s/octo-fiesta/compare/49695b4...abef519)

---

## dev-49695b4 — 2026-12-16

- [fix: scrobble songs once they are downloaded](https://github.com/V1ck3s/octo-fiesta/commit/39219566779c9fafc0c3c56470224173bc8614f7)
- [feat: let radios use only the provider's songs](https://github.com/V1ck3s/octo-fiesta/commit/ad118d2b676ea78e973f27a4dfb6b67e572fcd32)
- [docs: list every provider in the issue templates](https://github.com/V1ck3s/octo-fiesta/commit/49695b4ce6da6277bc3c9382b125cd9b0a51a17c)

[Compare 7d7bd1a...49695b4](https://github.com/V1ck3s/octo-fiesta/compare/7d7bd1a...49695b4)

---

## dev-7d7bd1a — 2026-12-13

- [feat: add provider radios to similar songs and provider similar artists to artist info](https://github.com/V1ck3s/octo-fiesta/commit/1fceffe0f8c6cfec8f143427f9c6bfcb7baf1a06)
- [docs: point to the wiki for compatible clients](https://github.com/V1ck3s/octo-fiesta/commit/8f2d748618700522dc80af467044cfe3dbf99824)
- [feat: add a youtube music provider and fill missing isrcs from musicbrainz](https://github.com/V1ck3s/octo-fiesta/commit/7a3d5f62afe90e456b64c9ba995cc77112e464e8)
- [feat: write label, barcode, advisory and every artist in m4a tags](https://github.com/V1ck3s/octo-fiesta/commit/6abf65f998233193b007ab3cd1690e768cdddb3a)
- [feat: write the explicit advisory in mp3 tags](https://github.com/V1ck3s/octo-fiesta/commit/87623a643210bff081973e9a65db530a7ddba737)
- [feat: make youtube music the default provider](https://github.com/V1ck3s/octo-fiesta/commit/2ada19dfe41854e6c49a6ff7bd70d962a2c456f8)
- [fix(ci): build a release image once for its version, latest and master](https://github.com/V1ck3s/octo-fiesta/commit/dc6e7dbc768fd5a97e560134f6ad8b49667a4834)
- [ci: sign the build provenance of docker images](https://github.com/V1ck3s/octo-fiesta/commit/7d7bd1a01a62538f752f1bb28cc64bf62f96b586)

[Compare 01cdf53...7d7bd1a](https://github.com/V1ck3s/octo-fiesta/compare/01cdf53...7d7bd1a)

---

## dev-01cdf53 — 2026-12-12

- [fix: follow Deezer's next pages for an artist's full discography](https://github.com/V1ck3s/octo-fiesta/commit/77f0c4813dbaae49510af3b580af77b277f1540b)
- [fix: open an external playlist with getPlaylist](https://github.com/V1ck3s/octo-fiesta/commit/acfde3cdfbfa58ccfc9b7ac48c1f1950d3855a7f)
- [fix: relay repeated ids as separate parameters](https://github.com/V1ck3s/octo-fiesta/commit/259e01b7a06f18661be084a10ac3bd59a9bdcae1)
- [fix: find a track again after a retag changes its library id](https://github.com/V1ck3s/octo-fiesta/commit/624b2458ab6d3246ac63584e440e324a017a2ab0)
- [fix: scan the library with the next admin when the first user is not one](https://github.com/V1ck3s/octo-fiesta/commit/0a443763a4ab7a7287b9219a8a5af80929159bd4)
- [fix: add external songs to a playlist without making the client wait](https://github.com/V1ck3s/octo-fiesta/commit/7741a728d584019e615769f1527f85b38cb06dcc)
- [feat: options to space out background downloads](https://github.com/V1ck3s/octo-fiesta/commit/e4bb91ff90efd4d2d18bf44c67f08cf066560b4f)
- [fix: keep the place and tags of a library file on quality upgrade](https://github.com/V1ck3s/octo-fiesta/commit/bc5b6282bc64bc3a6d6410d02240c5dffe5e55c3)
- [fix: wait for a track queued by a hifi-api instance](https://github.com/V1ck3s/octo-fiesta/commit/41abd08dbc9ff12c8cf5102014626213a480d6ef)
- [fix: star an external artist through the library artist of the same name](https://github.com/V1ck3s/octo-fiesta/commit/1b516ed20a420e91246edda31b2e8024d38a69ef)
- [List one copy of an album the provider returns several times (#371)](https://github.com/V1ck3s/octo-fiesta/commit/89dfec785d4d6a8ce359b9a7644d452cdb9ed31e)
- [chore: move to .NET 10](https://github.com/V1ck3s/octo-fiesta/commit/d11b1c4dfc8a3cfc2acdcc81f483f1c34d8dac89)
- [docs: add a project logo to the readme](https://github.com/V1ck3s/octo-fiesta/commit/88a8ed004e3570398fd92de3ced68de12e47dd09)
- [docs: name the subsonic library in the readme tagline](https://github.com/V1ck3s/octo-fiesta/commit/28378c0767cd2660cbc64dd03429646afe75b14f)
- [feat: use the isrc to tag m4a files, read it from yandex and match library files by it](https://github.com/V1ck3s/octo-fiesta/commit/b866879974cfff5551f81ff29f0fc1c776b0f5db)
- [feat: replace the squidwtf provider with a hifi-api mode of the tidal provider](https://github.com/V1ck3s/octo-fiesta/commit/6f48f4e7bf90d678ac3da1e795e44d7d04278267)
- [feat: add an apple music provider served by an alacarte instance](https://github.com/V1ck3s/octo-fiesta/commit/4367980a511ce604063b8ca3ebc914d27d8c2eb4)
- [docs: link every credentials guide and draw the architecture in mermaid](https://github.com/V1ck3s/octo-fiesta/commit/01cdf53ccdd2b0fb953a7500d73749c83f823985)

[Compare 24f2a9b...01cdf53](https://github.com/V1ck3s/octo-fiesta/compare/24f2a9b...01cdf53)

---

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

