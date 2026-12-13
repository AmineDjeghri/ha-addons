# Changelog

For full upstream release notes see the [official AIOStreams releases](https://github.com/Viren070/AIOStreams/releases).

## nightly-70fe060 — 2026-12-13

- [fix(android): make the AC-3 encoder's packet buffer little-endian](https://github.com/Viren070/AIOStreams/commit/53b6cd10e8d707f5eb046d7a21a2570ecfbc51d6)
- [chore(android): release 0.20.1 (#2117)](https://github.com/Viren070/AIOStreams/commit/95aa2330f757ee990aed9dfda717baf61aa96e6e)
- [feat(web): add a custom subtitle font file](https://github.com/Viren070/AIOStreams/commit/ddaa61f7b4e647999ee9ac82d55aaad28cebe0aa)
- [fix(web): sign in as the primary after the hand-off PIN prompt](https://github.com/Viren070/AIOStreams/commit/dc4723db5dbad2a3370b35191432c5618595841e)
- [fix(desktop): default image-subs-hdr-peak to sdr on Windows](https://github.com/Viren070/AIOStreams/commit/6bfb669c53871686bf7853fde3d88751e9f807e7)
- [feat(web): add a subtitle brightness setting for HDR video](https://github.com/Viren070/AIOStreams/commit/5fc76276f70c47d3bf0fe8967f63f465994d8e65)
- [build(android): update libs for subtitles in PQ video's colour space](https://github.com/Viren070/AIOStreams/commit/0b6fd6eddb3433ad113856d92c451eb81be1d01a)
- [build(desktop): update libs for subtitles in PQ video's colour space](https://github.com/Viren070/AIOStreams/commit/6740d58e4af1434b5fb9849c78c32d715def5135)
- [perf: update aiostreams-engine to v1.2.8](https://github.com/Viren070/AIOStreams/commit/5c2b2ac10d754ea0a6ee4a27db75485297a509d4)
- [fix(builtins): apply .torrent lookups to private trackers' results](https://github.com/Viren070/AIOStreams/commit/d21c964b448ab1624171988f478bea7c0799b7ed)
- [chore(l10n): update Malay translation](https://github.com/Viren070/AIOStreams/commit/fe055b50b72a3fdcb0b13117833ecbb569a60892)
- [chore(l10n): add Vietnamese translation](https://github.com/Viren070/AIOStreams/commit/968ce69aed095de6bf9b3468b82bf64a31054d9b)
- [chore(l10n): add Vietnamese translation](https://github.com/Viren070/AIOStreams/commit/599043bab0ff28d0daecaed6ddbc40cd2fb4541a)
- [chore(l10n): update Vietnamese translation](https://github.com/Viren070/AIOStreams/commit/b0ce8119f7d6412af496f868ecf3a9e749c92b1c)
- [chore(l10n): update translation files](https://github.com/Viren070/AIOStreams/commit/bb2e1f1892c1fa27c411b713ebf6b872e2dd8f71)
- [chore(l10n): update Vietnamese translation](https://github.com/Viren070/AIOStreams/commit/ecc9a26d1b3af39a92d7123d82f477f2ea34b7e3)
- [chore(l10n): update Vietnamese translation](https://github.com/Viren070/AIOStreams/commit/c8b740f5520a0800eb94fc00f404df14b9c53b85)
- [chore(l10n): update Vietnamese translation](https://github.com/Viren070/AIOStreams/commit/be2d400f3b5369095aa6d398655fc6f24c694bec)
- [chore(l10n): update Polish translation](https://github.com/Viren070/AIOStreams/commit/b3a38c8c52a0269911fefb6fc7eb7097b22aafdf)
- [chore(l10n): update Italian translation](https://github.com/Viren070/AIOStreams/commit/2c5d256fc0b500b1c80ad3cc2643f5c928397fe1)

[Compare 4153aec...70fe060](https://github.com/Viren070/AIOStreams/compare/4153aec...70fe060)

---

## nightly-4153aec — 2026-12-09

- [feat(media-info): replace instance serving with community site lookups](https://github.com/Viren070/AIOStreams/commit/20e65a968f7b3124060c8082f343f9eb5b28e30b)
- [feat(media-info): send probes to the community site without storing them](https://github.com/Viren070/AIOStreams/commit/714cf916685732b1fabd711cd4d8f324662d5795)
- [fix(media-info): count a release's files across sources and match movies by size](https://github.com/Viren070/AIOStreams/commit/fef553944023542f08ac0dc18f4774543e7cf19d)
- [perf(media-info): check the community filter without BigInt](https://github.com/Viren070/AIOStreams/commit/7d12bbf2349ebd57f0fdccd3fe54aa6d9215fa10)
- [feat(media-info): exchange packed releases with the community site](https://github.com/Viren070/AIOStreams/commit/98985a735024b3aa1729b091fd212505f0673286)
- [fix(usenet): add the release from the resolve's NZB when the engine lacks it](https://github.com/Viren070/AIOStreams/commit/6f4c97a9c89f3ce4673ef596e33860ee5368da65)
- [fix(builtins): key Prowlarr's usenet results by indexer and guid](https://github.com/Viren070/AIOStreams/commit/9914fb22560b3b69fc8674cbd922c99a7c22e7dc)
- [fix(builtins/prowlarr): give usenet results a release key](https://github.com/Viren070/AIOStreams/commit/b940b729de687945e568ef3606a1b02b131a7f6c)
- [fix(media-info): give Prowlarr download links no nu1 key](https://github.com/Viren070/AIOStreams/commit/9342a5fe83cc3f003abcc366a8188b5a1acaf414)
- [docs: update](https://github.com/Viren070/AIOStreams/commit/cf4317f04894a5a0582fda863bacdce471f5ce00)
- [chore(l10n): update Greek translation](https://github.com/Viren070/AIOStreams/commit/4c80a858459f07aa93d0f381953046ad74f44747)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/a32e2cf543407d197068646e3119171e97b65991)
- [chore(l10n): update Malay translation](https://github.com/Viren070/AIOStreams/commit/957a8e6ecba13a76227d55c1de958a0239916f81)
- [chore(l10n): update Hebrew translation](https://github.com/Viren070/AIOStreams/commit/8c3c6110b5a9978ed90735e04dccd64d167009df)
- [chore(l10n): update Catalan translation](https://github.com/Viren070/AIOStreams/commit/577aacb19cb56574abc68016448b2b3a61a13015)
- [chore(l10n): update Malay translation](https://github.com/Viren070/AIOStreams/commit/eaac2db81c25aa9af72cd4ca9741d5f60d9be835)
- [chore(l10n): update Swedish translation](https://github.com/Viren070/AIOStreams/commit/51fce0ca9a8decf92294acd5ad2cfbf50998a912)
- [chore(l10n): update Swedish translation](https://github.com/Viren070/AIOStreams/commit/21a59a43e56f7ba2ef1044ab48d88fff5bbb6486)
- [chore(l10n): update Swedish translation](https://github.com/Viren070/AIOStreams/commit/a327eeadcec42fec7ab5cd59dccde8cf82b57d45)
- [chore(l10n): update Swedish translation](https://github.com/Viren070/AIOStreams/commit/7ea668f81e14648e28d85639de55bcb67fb20926)

[Compare d5beceb...4153aec](https://github.com/Viren070/AIOStreams/compare/d5beceb...4153aec)

---

## nightly-d5beceb — 2026-12-07

- [build: update aiostreams-engine to v1.2.6](https://github.com/Viren070/AIOStreams/commit/e4b3a3b670b388ad68a05860120dfa78cde5d0a9)
- [fix(usenet): check a link's post before grabbing its nzb again](https://github.com/Viren070/AIOStreams/commit/9098dc9c9c0e085746606f038052e9a7c9422238)
- [build(ui): prepare the package for npm](https://github.com/Viren070/AIOStreams/commit/d0c977fea8774279f3e52dd612fcd6f2ea52eec2)
- [docs: capitalise AIOStreams in generated env var labels](https://github.com/Viren070/AIOStreams/commit/ab10585b98b93dcd51515aacaf64d5423933f020)
- [feat(community): add settings for the community site](https://github.com/Viren070/AIOStreams/commit/33a671b70e5c0d75f0ff1658b2b4db28dd922117)
- [feat(community): load the community trust list into the allowlist](https://github.com/Viren070/AIOStreams/commit/76f3a060bf3639aa2012a0b076802e5048eeaa0a)
- [feat(web): add CSS from the community site or an address](https://github.com/Viren070/AIOStreams/commit/1f3f7aee0be568e59565c84cb7278158f4211727)
- [feat(frontend): browse templates and formatters on the community site](https://github.com/Viren070/AIOStreams/commit/f315e47ab805676d4b3ca280d95e852384a39020)
- [feat(frontend): add community lists to regex and expression slots](https://github.com/Viren070/AIOStreams/commit/829290c35a5cf69987e82956330fdf1f46d7e093)
- [docs: read the public instances from the community site](https://github.com/Viren070/AIOStreams/commit/23363884eea2748a266fb77e4475cccb8ae21134)
- [refactor(community): remove instance-local sharing](https://github.com/Viren070/AIOStreams/commit/49158cf2fa6ea46833c80a2c3c4ceac0647862c1)
- [feat(media-info): check the lookup address's key filter before asking it](https://github.com/Viren070/AIOStreams/commit/68008f7102c4967ccea1802ce38e4f013123d47c)
- [feat(media-info): add a community site target for probes](https://github.com/Viren070/AIOStreams/commit/3dfad21866ed271a91e5befcb7a8bb141e33b765)
- [feat(web): link quick filter packs and add packs from the community site](https://github.com/Viren070/AIOStreams/commit/4ce38e8eb11fca8f0279c1a4ded8a12045978386)
- [feat(web): add Drop show to the menu of next up's episodes](https://github.com/Viren070/AIOStreams/commit/370feb9f840c1899c2f2bdeee8b4b963a00b4ffb)
- [feat(web): merge continue watching and next up by default](https://github.com/Viren070/AIOStreams/commit/d5becebe9d7f299404f69c99243f4a8c70d422c2)

[Compare 8582a32...d5beceb](https://github.com/Viren070/AIOStreams/compare/8582a32...d5beceb)

---

## nightly-8582a32 — 2026-12-06

- [build: update aiostreams-engine to v1.2.5](https://github.com/Viren070/AIOStreams/commit/8582a326dade7c82e74a5843c7043d5125aa0b6a)

[Compare 7a4f0e4...8582a32](https://github.com/Viren070/AIOStreams/compare/7a4f0e4...8582a32)

---

## nightly-7a4f0e4 — 2026-12-05

- [feat(presets): add Cauldron (#2013)](https://github.com/Viren070/AIOStreams/commit/21f8730d5424c94358e7f883d15a8fe064aa8af7)
- [feat(media-info): probe TorBox torrents on play (#2014)](https://github.com/Viren070/AIOStreams/commit/f8313a4d6fb02851aeaf08b3056f94bfb455a31c)
- [feat(jellyfin): offer torrent versions to clients that send EnableTorrents](https://github.com/Viren070/AIOStreams/commit/e059de2314bc51839c25b0538a09e6dabda3d182)
- [feat(web): fail over to the next version when one fails or stalls](https://github.com/Viren070/AIOStreams/commit/d6fb74c703dbbaf4b0ce026ca3053bb6fcf89954)
- [feat(web): stream torrent versions with the apps' engine](https://github.com/Viren070/AIOStreams/commit/f5abe6ad9111c8363e559256b5b6b39a2ded2fdd)
- [feat(torrent): add the aiostreams service's torrent half](https://github.com/Viren070/AIOStreams/commit/b795241af5d391b48b9c892966ac71cc6d381881)
- [feat(usenet): stream releases with the engine program](https://github.com/Viren070/AIOStreams/commit/841f3473b95d15576748cb024b14afff8ac13e60)
- [feat(debrid): rename the stremio_nntp service to nntp](https://github.com/Viren070/AIOStreams/commit/4249beeae5d03f37776a803e46b35f252647a4da)
- [feat(jellyfin): add a usenet field to versions and EnableUsenet to PlaybackInfo](https://github.com/Viren070/AIOStreams/commit/7fa12e106b3fd4d493f015a5332d3f1659566c4a)
- [feat(web): stream usenet versions with the apps' engine](https://github.com/Viren070/AIOStreams/commit/0d99cf06981936a258e9fb0e27dda42febb137ce)
- [refactor(usenet): move the share tree and arr client plumbing to shared modules](https://github.com/Viren070/AIOStreams/commit/fd42fce7d8619f9442189eb482fc88b65e8bcd32)
- [feat(torrent): add a qBittorrent-compatible API](https://github.com/Viren070/AIOStreams/commit/fef3a5ce923805c07412accb61ef4cc52aea15ce)
- [fix(arr): link a download whose repair was queued before it was linked](https://github.com/Viren070/AIOStreams/commit/9ea0f61bfe685044cf0031b6feb18df315023c76)
- [feat(media-info): probe torrents through the engine](https://github.com/Viren070/AIOStreams/commit/06b22c98dcfcca371663a5e7f2d3811e3536d30a)
- [feat(dashboard): add the engine dashboard](https://github.com/Viren070/AIOStreams/commit/1e534b73143d993d6fd8d4eeec5d2adc889f4280)
- [fix(media-info): queue a library entry's probes as earlier ones end](https://github.com/Viren070/AIOStreams/commit/abd303300c7fc5ee50cc3a175e92d31baa8f7802)
- [refactor: serve the engines' files from /api/v1/engine/stream](https://github.com/Viren070/AIOStreams/commit/a1551df09c8201f634b011b9fdb6aadeb535b2ad)
- [feat(media-info): read probe ranges from the engines at background priority](https://github.com/Viren070/AIOStreams/commit/8d0ec3ef6f946184878a7038f8da7faf96ad5e46)
- [feat(watch-state): send dismissed when UserData clears a resume point](https://github.com/Viren070/AIOStreams/commit/6e8b77cf4a54b4949f9508806a6f7eea91ad3cb5)
- [perf(media-info): read streams and frames in one ffprobe run](https://github.com/Viren070/AIOStreams/commit/61606ac5fa247dd9f5261263ec325ab8bf1ae682)

[Compare 89f03f6...7a4f0e4](https://github.com/Viren070/AIOStreams/compare/89f03f6...7a4f0e4)

---

## nightly-89f03f6 — 2026-11-25

- [Merge pull request #1800 from Viren070/weblate-aiostreams-web-app](https://github.com/Viren070/AIOStreams/commit/fdb611832a3d43bb35582374c60764a31f07a920)
- [chore(smart-tv): update the web app (#1786)](https://github.com/Viren070/AIOStreams/commit/3727a19195de932b99f33089735a20add12d48bf)
- [chore(desktop): update the web app (#1788)](https://github.com/Viren070/AIOStreams/commit/fb075f1e10a00f7a4fecc93b406846a4c25fe9c8)
- [chore(android): update the web app (#1787)](https://github.com/Viren070/AIOStreams/commit/774f341dd6835172395c66b1912d8d18099f509b)
- [chore(smart-tv): release 0.10.0 (#1801)](https://github.com/Viren070/AIOStreams/commit/b430d1a5b3b99f2c39327e41608a1749e6601488)
- [chore(desktop): release 0.25.0 (#1794)](https://github.com/Viren070/AIOStreams/commit/b34152eeeed0046d6727da18d52005d1e6378657)
- [chore(android): release 0.15.0 (#1802)](https://github.com/Viren070/AIOStreams/commit/7f503d67c0de6cf2b7e67badc826ec890d830d32)
- [chore: release 2.38.0 (#1654)](https://github.com/Viren070/AIOStreams/commit/0f1a7cfca667ce8704a3ac7777e19d9596f26744)
- [chore(l10n): update German translation](https://github.com/Viren070/AIOStreams/commit/7178f0c5bb97e8e74b4a99a017c554b86c34e59c)
- [chore(l10n): add Romanian translation](https://github.com/Viren070/AIOStreams/commit/18ad2582741c93de52cb29743cd427134cc63bd8)
- [chore(l10n): add Romanian translation](https://github.com/Viren070/AIOStreams/commit/4d6b4da745e5763c5e3a19d436e5d6c3330fdf33)
- [chore(l10n): update Romanian translation](https://github.com/Viren070/AIOStreams/commit/36b93ba4a152c2dc48259df7c82687389a6279ec)
- [chore(l10n): update translation files](https://github.com/Viren070/AIOStreams/commit/99883beaca40ba2a1bfbdd155e52ee4b19ca0cb1)
- [chore(l10n): add Arabic translation](https://github.com/Viren070/AIOStreams/commit/96ea044642b87586df4e60cf01acfe34e01b390c)
- [chore(l10n): add Arabic translation](https://github.com/Viren070/AIOStreams/commit/f1daa59460ca70a1444419982ed906e4de87cc19)
- [chore(l10n): update Romanian translation](https://github.com/Viren070/AIOStreams/commit/d0d37e7bc39fd1d4689905fd078fc77e7992db4f)
- [chore(l10n): update Romanian translation](https://github.com/Viren070/AIOStreams/commit/7487a6af6ac41c80561b6ed48fc2484d645f8f19)
- [chore(l10n): update Arabic translation](https://github.com/Viren070/AIOStreams/commit/71a73748538dcae927ed82b071a92e477dea5809)
- [chore(l10n): update Arabic translation](https://github.com/Viren070/AIOStreams/commit/9bd3be34e855a0f836c6c6349316e267f868656f)
- [chore(l10n): update Arabic translation](https://github.com/Viren070/AIOStreams/commit/e14abea038dcb884d664f00bb2ddfd82801fa298)

[Compare 8eb12ba...89f03f6](https://github.com/Viren070/AIOStreams/compare/8eb12ba...89f03f6)

---

## nightly-8eb12ba — 2026-11-14

- [feat(android): add an upscaling network and run ExoPlayer's video through it](https://github.com/Viren070/AIOStreams/commit/8efcbbcbaf10d2e630699bf6b252a5058565f3ef)
- [feat(android): apply the upscaling network and the user's shaders in mpv](https://github.com/Viren070/AIOStreams/commit/cbe3b3ef4b70eb6592b125cf51f53c0dd2a0cafd)
- [feat(web): add anime upscaling and mpv shaders to the Android app](https://github.com/Viren070/AIOStreams/commit/3c00dac5553628f575adb5e67aed847701ce5499)
- [docs: describe anime upscaling and mpv shaders in the Android app](https://github.com/Viren070/AIOStreams/commit/b5a444fe6db5189ea704d9422a86f3180eaa5980)
- [feat(desktop): apply the upscaling shader in mpv](https://github.com/Viren070/AIOStreams/commit/443c4e8d33ef7425c789c51596893ec6a987e399)
- [feat(web): offer anime upscaling in the desktop app](https://github.com/Viren070/AIOStreams/commit/4b2359434baf9fef9c1726a0c73b7ccf1c1725ff)
- [docs: describe anime upscaling in the desktop app](https://github.com/Viren070/AIOStreams/commit/9b4588977c9303ef1015057e85d85cd304ee29e3)
- [feat(android): show the starting logo until the page draws its splash](https://github.com/Viren070/AIOStreams/commit/b9cb1336b2881154d863048cb57493276f837926)
- [feat(web): add a launch splash to the standalone build](https://github.com/Viren070/AIOStreams/commit/f2da9cf639307a3b52394aabe273688d82c68589)
- [fix(android): keep live links out of the stream cache](https://github.com/Viren070/AIOStreams/commit/fe4f916a3bcb7d90ae98f5f43adbfd34b7b7ec27)
- [feat(core): look up a film's anime ids from the anime database](https://github.com/Viren070/AIOStreams/commit/4ac9da66518f697ab505543ba2d8177e540bdca6)
- [feat(jellyfin): add anime ids to films fetched on their own](https://github.com/Viren070/AIOStreams/commit/de255a23262b009cc4cfc4c66c73b16efe4adefe)
- [fix(web): blur unstarted episodes in the calendar](https://github.com/Viren070/AIOStreams/commit/edd0b428d694cd6ee8dd1c0904aa3c262a40bf18)
- [fix(web): mark the card whose menu is open and leave it unblurred](https://github.com/Viren070/AIOStreams/commit/ca637312a902199608917f72a2b2fc910da5e7a6)
- [fix(web): focus the item menu's first entry when keys open it](https://github.com/Viren070/AIOStreams/commit/3a4b481dee8ccf2095f8886bc701f0d0ded7d456)
- [fix(web): clear now playing when leaving the trailers](https://github.com/Viren070/AIOStreams/commit/76f7af913b8f47c9840bb979bab059f052c0c33d)
- [build(android): update libs for 32-bit unwind tables and Mbed TLS 3.6.7](https://github.com/Viren070/AIOStreams/commit/687faeda5c31221379a468640b1a8ccef0eeedfc)
- [fix(web): start the back slide only when Back leaves the page](https://github.com/Viren070/AIOStreams/commit/2e25752505d8468a4b3a37fcfb5828f71206fb63)
- [fix(android): read mpv's versions once and close it off the main thread](https://github.com/Viren070/AIOStreams/commit/9b04b526f0938bcb2662dd5bbec94a306ae103c3)
- [docs: add a download page and show the app's features on the home page](https://github.com/Viren070/AIOStreams/commit/363ffa12d111b82772673c35014c03ec8cd0acd3)

[Compare 1d680ef...8eb12ba](https://github.com/Viren070/AIOStreams/compare/1d680ef...8eb12ba)

---

## nightly-1d680ef — 2026-11-10

- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/b684eca55710db3c53403a176038025a99c03aac)
- [chore(l10n): update Norwegian Bokmål translation](https://github.com/Viren070/AIOStreams/commit/d1c7056ba468f26ea41a4a01625f18e44e0c1739)
- [chore(l10n): update Norwegian Bokmål translation](https://github.com/Viren070/AIOStreams/commit/710ca66f3862a024259c407176770a88e879d969)
- [chore(l10n): update Spanish translation](https://github.com/Viren070/AIOStreams/commit/dff1d198cd34aeebedc7d5dfa8b8c00826001ff5)
- [chore(l10n): update translation files](https://github.com/Viren070/AIOStreams/commit/474f92e43e5541c76c24b25cee2134dff93bdc00)
- [chore(l10n): update Italian translation](https://github.com/Viren070/AIOStreams/commit/3d548d4a1938793ea04cbd06b79bcacf017d6d01)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/4374695a9900e200de651497694554f4e2795955)
- [chore(l10n): update Italian translation](https://github.com/Viren070/AIOStreams/commit/bcb8ff3621f5ebbf21c1cf9d9b272555dc4e8b57)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/215d3ae18d3cb465c048c44db3ca82d3c6d803d2)
- [chore(l10n): update translation files](https://github.com/Viren070/AIOStreams/commit/89accbb6fafedcd10b581724d725e2570b975f72)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/ed9069d6d2a4734f7f3c7fabde61cc069c750177)
- [chore(l10n): update Indonesian translation](https://github.com/Viren070/AIOStreams/commit/d7232a1735e91531db6332ee8bd41f4d769fdc95)
- [chore(l10n): update Indonesian translation](https://github.com/Viren070/AIOStreams/commit/e741693ab69269f2f64322bc6b3ea664fc1ad2b9)
- [chore(l10n): update Polish translation](https://github.com/Viren070/AIOStreams/commit/8bbb86503d7aea2dbe9daf5a581cfee98d7d4fd2)
- [chore(l10n): update Italian translation](https://github.com/Viren070/AIOStreams/commit/e0eb5446b3e10af03aea8f4ff7ef73abe1feb14f)
- [chore(l10n): update French translation](https://github.com/Viren070/AIOStreams/commit/1f6cdddf7c8df336815f946bf512ddacb603a402)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/af5c3a1f941f9de0b4d56eb04ac6a437cd82cd85)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/d4a90f28cadab3e25266e08bae8c2c1c52ae26ac)
- [chore(l10n): update German translation](https://github.com/Viren070/AIOStreams/commit/3cd3240b87cffcde3f8c87a454b88a9756db147d)
- [chore(l10n): update Greek translation](https://github.com/Viren070/AIOStreams/commit/3720134fc04732aa5f446469ef83fd64cb694f40)

[Compare bdd9cbc...1d680ef](https://github.com/Viren070/AIOStreams/compare/bdd9cbc...1d680ef)

---

## nightly-bdd9cbc — 2026-11-08

- [fix(web): let popovers hide the app's video only where they cover it](https://github.com/Viren070/AIOStreams/commit/5820c19ede25802cbc135b20787d875b9f75967b)
- [fix(web): go up from the guide to the programme's buttons](https://github.com/Viren070/AIOStreams/commit/645059091b021bfc78b03f09011c26edccc46be1)
- [feat(web): pick the group picker's last group again when the keys come back to it](https://github.com/Viren070/AIOStreams/commit/2f4564f505c694055a75750d75b697538ffbac5d)
- [feat(web): start live TV without subtitles and keep track picks per channel](https://github.com/Viren070/AIOStreams/commit/7734333e3422f218e119463ac0066e091d130b48)
- [fix(core): ask live catalogs that take a search for channel matches](https://github.com/Viren070/AIOStreams/commit/8203fc818b5681392581ac863c561e4acc657474)
- [feat(android): write the app's log to a file that reports read](https://github.com/Viren070/AIOStreams/commit/67cdf5d0762db5f0050a897234e6411b2da5d124)
- [feat(desktop): fold mpv's log lines by kind and mask logins in links](https://github.com/Viren070/AIOStreams/commit/a2b388fd5adc165667e5a6bbabc8ca96f75d7047)
- [feat(web): log live recovery's reopens, give-ups and version switches to the app](https://github.com/Viren070/AIOStreams/commit/e1249ac3bdc0f501ced321827a5b680dbdb2bec3)
- [fix(android): cap the ASS lines kept in the Java heap](https://github.com/Viren070/AIOStreams/commit/0c20dacdf04b76b08454fbe486dacf5af0380d53)
- [fix(android): read the next engine's description once it has started](https://github.com/Viren070/AIOStreams/commit/970346d7e865f5e656263a6d73845c05915428ee)
- [feat(jellyfin): skip the subtitle lookup when PlaybackInfo sends SkipSubtitles](https://github.com/Viren070/AIOStreams/commit/5d5f3f0a8d7edc324d75515c3ce6847378b2435b)
- [feat(web): send SkipSubtitles on version list requests](https://github.com/Viren070/AIOStreams/commit/a51d1d287bd86bec320b9b5a0935ace148869d9b)
- [docs: describe the SkipSubtitles PlaybackInfo field](https://github.com/Viren070/AIOStreams/commit/bdd9cbc5cd24e1a1190cb841b2493af04d28bb4c)

[Compare 9cd6e24...bdd9cbc](https://github.com/Viren070/AIOStreams/compare/9cd6e24...bdd9cbc)

---

## nightly-9cd6e24 — 2026-11-07

- [fix(android): only count controllers with a stick or d-pad as gamepads](https://github.com/Viren070/AIOStreams/commit/31ccc515ce0e337b15f2da3a257b8f274a9239fb)
- [perf(web): stop re-rendering the player page on unchanged state reports](https://github.com/Viren070/AIOStreams/commit/37ab20fc1618a8027e4deebe4394cc18b8ddc7ef)
- [fix(android): also count button-only pads as gamepads](https://github.com/Viren070/AIOStreams/commit/77727c2cc2a2a87be520ca15c30688777b9cf302)
- [fix(presets/meteor): skip "donate" placeholder stream](https://github.com/Viren070/AIOStreams/commit/859e30dc65fdd0be359fd56659471bc298669ff4)
- [feat(posters): add custom poster URL service (#1739)](https://github.com/Viren070/AIOStreams/commit/dd620f5cdbbc1d85cf4d7b5bfa734d1250c8570a)
- [fix(android): start passthrough audio before its buffer fills (#1742)](https://github.com/Viren070/AIOStreams/commit/14d9d63fad60bc8884f7b390aaff2f0320616799)
- [feat(presets): add cinemeta preset (#1740)](https://github.com/Viren070/AIOStreams/commit/4c806af2775ca85414e7bf73dbf4ed28d28afc17)
- [fix(torrent-galaxy): use torrentgalaxy.online as default domain (#1738)](https://github.com/Viren070/AIOStreams/commit/f651b791b8d19f7ea3295df503f396c660ccab83)
- [fix(core): only set indexer/addon mediaInfoQuality when languages were returned (#1538)](https://github.com/Viren070/AIOStreams/commit/ed74a3bcafb881738cfd63aac1d93204ed92f0df)
- [fix(android): start a download's video without waiting for its subtitles (#1720)](https://github.com/Viren070/AIOStreams/commit/0dd6e42f901a8c39d7200bcd09cf51ac43b6c563)
- [feat(presets/newznab): add SearchNZB indexer (#1701)](https://github.com/Viren070/AIOStreams/commit/07b9861ac6baff4a0e31ba07e7e86f8032b127b5)
- [fix(jellyfin): rebuild movie-kind watch rows as movies](https://github.com/Viren070/AIOStreams/commit/26a72b681b8a8c5741862d90c8968151e429be76)
- [fix(web): reopen live sources that end, fail or stall](https://github.com/Viren070/AIOStreams/commit/efb11f31c17eb4a8a3e486ea065afd30730d2e50)
- [feat(android): load live sources at their live edge](https://github.com/Viren070/AIOStreams/commit/6e56f20abc587103065257bd0cf984a9dd028819)
- [feat(web): tell the app's player when a source is live](https://github.com/Viren070/AIOStreams/commit/049cd02ecc66502bfc51738c2e4b6384ec51e463)
- [fix(jellyfin): tell live playback by its item when its version is unknown](https://github.com/Viren070/AIOStreams/commit/c0723d9ec866b407ba69956b91454737b91fcfef)
- [feat(web): add a start page setting](https://github.com/Viren070/AIOStreams/commit/008eae29a51009af72fbb5e9452eb2de9eaf6150)
- [feat(web): list every page in the bottom bar and its menu](https://github.com/Viren070/AIOStreams/commit/2c77b3e44e6f4968aa2f36ba1dcd4df104c5f503)
- [docs: add the bottom bar's page hooks](https://github.com/Viren070/AIOStreams/commit/ad19e87edbd7aa5ee3935013964518251c5f481d)
- [fix(web): drop a live playback's unsent stop](https://github.com/Viren070/AIOStreams/commit/b475694f0fad94efeb924c7d8bbaaec91797370c)

[Compare c4afd6e...9cd6e24](https://github.com/Viren070/AIOStreams/compare/c4afd6e...9cd6e24)

---

