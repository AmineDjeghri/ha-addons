# Changelog

For full upstream release notes see the [official AIOStreams releases](https://github.com/Viren070/AIOStreams/releases).

## nightly-3afcd3f — 2026-12-25

- [fix(web): leave out a download's time left under a minute](https://github.com/Viren070/AIOStreams/commit/bbfa715a157a7df0142337609a0752e8bad2a68a)
- [fix(web): move side panels in by the safe area](https://github.com/Viren070/AIOStreams/commit/b59327c193e993a8f794bb2548abce448d15aad8)
- [feat(web): add the iOS and Apple TV hosts](https://github.com/Viren070/AIOStreams/commit/7960d4ca63fab51f6cd33ebd9218fffedd305818)
- [feat(web): add SenPlayer and VidHub to the link players](https://github.com/Viren070/AIOStreams/commit/961bd420dc10dfba1e54d23eae8061c4a7502f1e)
- [feat(apple): add the iOS and Apple TV apps](https://github.com/Viren070/AIOStreams/commit/cb073699620707a14dab61aba90c9801f1a51c31)
- [fix(android): retry a download's subtitles and artwork only twice](https://github.com/Viren070/AIOStreams/commit/5f8ddbced8b1bf8631825254970681a063b39df8)
- [fix(desktop): retry a download's subtitles and artwork only twice](https://github.com/Viren070/AIOStreams/commit/9a96729c87c63b43870b1ada62037617e58ae495)
- [fix(web): send the TV home screen's list only while signed in](https://github.com/Viren070/AIOStreams/commit/6506f3ca2c79a971e3ccb69d4e31b2a1286696ad)
- [docs: describe the iOS and Apple TV apps and link their downloads](https://github.com/Viren070/AIOStreams/commit/5fed507f482bd9a51d8500175a03b0140ca8ff6a)
- [ci(apple): build and publish the iOS and Apple TV apps](https://github.com/Viren070/AIOStreams/commit/59bae65837dff21d3ab616bb6cb4176030ba4215)
- [fix(web): send the subtitle font to the renderer's libass canvas](https://github.com/Viren070/AIOStreams/commit/e0f7a17f3dff1237463fbcdf8998ae44ca9b7768)
- [chore: update the renderer to v0.8.0](https://github.com/Viren070/AIOStreams/commit/3fd51f9ed80187fd98d906c1b0690d01809ffbda)
- [ci: run server nightlies one at a time](https://github.com/Viren070/AIOStreams/commit/d692eb79b5d66f4dc634f34a2f0471a18764503b)
- [ci(desktop): list the AppImage's slim packages without GitHub's API](https://github.com/Viren070/AIOStreams/commit/0de13354d199f8dbc1c2bf950ca27e24e6907b62)
- [ci: update vpk, cargo-about and .NET](https://github.com/Viren070/AIOStreams/commit/db4260ee9dbcc6e09650e6116bacaac3efeb7d72)
- [ci: rework what the workflows cache](https://github.com/Viren070/AIOStreams/commit/d74d2139c8ce42ee54b7f746fdb9cc73bf4a5a48)
- [fix(web): mark the settings columns with data-nav-pane](https://github.com/Viren070/AIOStreams/commit/30fdd6b5dae8e2bfce187ba617b8c597757c6e51)
- [fix(web): let left and right leave a field from its text's ends in the TV layout](https://github.com/Viren070/AIOStreams/commit/29233ca6d5df3a51dbf9ee8804f7813592812369)
- [fix(web): scroll the open dialog on up and down when focus is outside it](https://github.com/Viren070/AIOStreams/commit/ff252d194c360f0b1fa442a9731713a1e3acb070)
- [fix(web): clear data-nav-out from cards whose content is dropped](https://github.com/Viren070/AIOStreams/commit/6e82c42d912a54ee869025afa341626f507d8b04)

[Compare a5dd3b7...3afcd3f](https://github.com/Viren070/AIOStreams/compare/a5dd3b7...3afcd3f)

---

## nightly-a5dd3b7 — 2026-12-24

- [fix(web): give focus back from a calendar day's list, and close it on a pick](https://github.com/Viren070/AIOStreams/commit/df88fa668ef93bfe28d81001c3a5ea4f84fc7531)
- [feat(web): pick a page's catalog or group from its title, with its controls in one bar](https://github.com/Viren070/AIOStreams/commit/f07d3e0010311427814c445998c06e5919c386af)
- [feat(web): draw the docked player's video beneath the page](https://github.com/Viren070/AIOStreams/commit/b7be2355b63ac7d0abd3e6d4b35d2a56d17e0464)
- [feat(web): show the current time on the guide's now line](https://github.com/Viren070/AIOStreams/commit/88288d7737ea6b083bce638be5798e3c7f2e5066)
- [feat(web): move Back to the page's header before the navigation](https://github.com/Viren070/AIOStreams/commit/a0477ebf99134bae4151a99a46406d148cd2a938)
- [fix(web): open a Live TV view on the playing channel](https://github.com/Viren070/AIOStreams/commit/3b69592bff8e633f1c259edd2d7eeb7ddf7bebf1)
- [perf(web): match the window controls' :has() rules by class](https://github.com/Viren070/AIOStreams/commit/46323e8086a5457115a63c0bf9236454f35426b5)
- [perf(web): measure a docked preview only on scrolls around it](https://github.com/Viren070/AIOStreams/commit/6630935885c611b57a4c8f79d0ffe9c0f2fefcf8)
- [fix(web): start a player link's query at its first remaining parameter](https://github.com/Viren070/AIOStreams/commit/67998cb63f2799e1154eb0d3e585065062a2ca5d)
- [fix(web): wait for a title's details when its row copy lists no trailers](https://github.com/Viren070/AIOStreams/commit/dccce42e95b3bba9da24cbe0d8330b8218179285)
- [fix(web): share the session's server info with the theme styles](https://github.com/Viren070/AIOStreams/commit/50db7398616bf3b33c28389c9c4dd32c4cf18992)
- [fix(web): save paged lists a page at a time, each read as the list asks for it](https://github.com/Viren070/AIOStreams/commit/ddb6fab3d6ceabd2cf15fe25dae0c936a4572ea4)
- [fix(web): play a programme's channel live when its catch-up ends while still on air](https://github.com/Viren070/AIOStreams/commit/f7a8f39d491a1e00616f531056f991b9b4b7afec)
- [fix(web): put back the lines of a WireGuard file typed on one line](https://github.com/Viren070/AIOStreams/commit/998b45ae9ee9e3ad7f3ac7f015d53feb4157a271)
- [fix(web): remember track picks per movie](https://github.com/Viren070/AIOStreams/commit/1bba69bcb6daa26d07cd7f8c95a55dbedc84e959)
- [fix(web): open an app link to the page shown in its place](https://github.com/Viren070/AIOStreams/commit/7ff1bda875bdbe39b581e7c9103823652a1a6a88)
- [fix(web): open a version that never loaded as it first would on the next engine](https://github.com/Viren070/AIOStreams/commit/6fed39f04668ffaeac180e188676fb991fc0d74d)
- [fix(web): ask for a GPU adapter before playing with WebGPU](https://github.com/Viren070/AIOStreams/commit/a67cb5ebf7281de5e0023f94f344e758cddff7c7)
- [feat(web): add Hidden page names to the TV rail](https://github.com/Viren070/AIOStreams/commit/a734950d7e5b129ffb099474748446cd0e3a5a99)
- [perf(web): match the art wash's rules by class](https://github.com/Viren070/AIOStreams/commit/7a53e1c12e152a2732f623ecc0fd3803649e0a98)

[Compare 00440a1...a5dd3b7](https://github.com/Viren070/AIOStreams/compare/00440a1...a5dd3b7)

---

## nightly-00440a1 — 2026-12-22

- [fix(web): show the crash dialog before signing in](https://github.com/Viren070/AIOStreams/commit/0bed5705f3061df04353cd5a28bc3688653da523)
- [docs: describe the LG and Samsung apps and link their downloads](https://github.com/Viren070/AIOStreams/commit/11aed98d2e8addb9f6d92c917deb2cd79cbe1f04)
- [fix(web): start a focus move from a scrolled-out item at its scroller's edge](https://github.com/Viren070/AIOStreams/commit/de1d389f46a778347ea755b0b01a6bf8bdc13416)
- [refactor(web): build the apps' bridge into bridge.js](https://github.com/Viren070/AIOStreams/commit/202608cb1ace70a4ed233e7e9da950fa4a4b7c98)
- [refactor(android): use the web app's bridge.js](https://github.com/Viren070/AIOStreams/commit/c14c2e642507a0b1e3805d033053c842a40ecae5)
- [refactor(desktop): use the web app's bridge.js](https://github.com/Viren070/AIOStreams/commit/d00ab69f7e061dec2a47c1e273be7fd541314703)
- [refactor(tizen): use the web app's bridge.js](https://github.com/Viren070/AIOStreams/commit/71b97c021101d3ff02f17199e276667cf7b2c0a0)
- [refactor(webos): use the web app's bridge.js](https://github.com/Viren070/AIOStreams/commit/d9193062df25d03c977e2e0e4e3c5adc641c74c8)
- [refactor(web): add host.app in place of appKind()](https://github.com/Viren070/AIOStreams/commit/26a8e36a756b126aa9b85cb55bdc7f481578468a)
- [feat(web): add a TV layout setting](https://github.com/Viren070/AIOStreams/commit/64bc21f92779b756deae1a9d055389572ee5b59e)
- [fix(web): show the player settings each app declares](https://github.com/Viren070/AIOStreams/commit/05ffda55a1967562fe1b6f44f395973bcc24da91)
- [refactor(android): add the player's features and settings to the bridge facts](https://github.com/Viren070/AIOStreams/commit/088aceacfdc048eb678e9aabec9468fe68582ac5)
- [refactor(desktop): add the player's features and settings to the bridge facts](https://github.com/Viren070/AIOStreams/commit/7c8be3be04f07bbc8f8fae50630c1ea23ce1f45f)
- [refactor(tizen): add the player's features and settings to the bridge facts](https://github.com/Viren070/AIOStreams/commit/4dd2a76e155c44898d5c92d5391e502818567970)
- [refactor(webos): add the player's features and settings to the bridge facts](https://github.com/Viren070/AIOStreams/commit/b5e3fd8c644af697cb6cf5c19e9338ed75369650)
- [refactor(web): add host members for the apps' updates, reports, Discord and window](https://github.com/Viren070/AIOStreams/commit/afed00bab14feefd7d66b799decaf2ff6a4f465e)
- [refactor(web): read the apps' bridge only in lib/hosts](https://github.com/Viren070/AIOStreams/commit/e8736916bdf1a3a23c0414e19d57214583369414)
- [refactor(web): replace the remaining host-name checks with host members](https://github.com/Viren070/AIOStreams/commit/9d0a4216d3b9e8b562562d30386e295402733b1a)
- [fix(android): count only crashed renderer starts as failed](https://github.com/Viren070/AIOStreams/commit/988d975b3678c10258dd7db1caa4ba3dda1c63da)
- [feat(android): offer the app's own renderer on every device](https://github.com/Viren070/AIOStreams/commit/e58faa9fd0223a85d0571a272d49ea49f477a9ca)

[Compare 8ef5bfb...00440a1](https://github.com/Viren070/AIOStreams/compare/8ef5bfb...00440a1)

---

## nightly-8ef5bfb — 2026-12-21

- [refactor(android): put the page behind an interface](https://github.com/Viren070/AIOStreams/commit/9d29e92d86f0f812049ab5fbcb68af596d789ee4)
- [feat(android): draw the page on TVs with the app's own renderer](https://github.com/Viren070/AIOStreams/commit/5b7f1bc3500fcc7f3aa84f4c103bd4769aabf598)
- [refactor(web): split media-row into a folder](https://github.com/Viren070/AIOStreams/commit/4a6e324c1d879defca15834904c75b443d0a5f3d)
- [build(web): add LEAVE_OUT to leave folders out of a standalone build](https://github.com/Viren070/AIOStreams/commit/25a47dbfae5719e19ba8d33c0531e8a4b63edcde)
- [build(android): make inspectable builds profileable](https://github.com/Viren070/AIOStreams/commit/0adcff850ae441a8b927de7c79e9b8cff7293588)
- [fix(web): draw grid cells just past the sides of the view](https://github.com/Viren070/AIOStreams/commit/9d3b07042657d717e702fb8fd7c8a1629553aa6b)
- [perf(web): draw the artwork wash in pieces where no worker can](https://github.com/Viren070/AIOStreams/commit/7a022237f659cedf725d8668e4a32cd0163a28ea)
- [perf(web): draw fewer cards in rows on TVs](https://github.com/Viren070/AIOStreams/commit/4dac3d18258fffcf4c6c94e88021cabb380331ad)
- [fix(web): let focus stop at a row still loading](https://github.com/Viren070/AIOStreams/commit/48d3bab496167ee74bd19026956dcca317710596)
- [feat(android): publish APKs with compressed libraries and update from xz copies](https://github.com/Viren070/AIOStreams/commit/d0438de00fc4ee6677d23b01486b79da230c2738)
- [fix(web): scroll the settings tabs and content in their own panes](https://github.com/Viren070/AIOStreams/commit/a32287b9935e98ed318e14de8cf7513c82ea942c)
- [perf(web): render what is under a title's header after it](https://github.com/Viren070/AIOStreams/commit/3a94dcb77c40e629b7780846c773784b103a4643)
- [fix(web): default the offline cache to 50 MB on TVs](https://github.com/Viren070/AIOStreams/commit/a572eaf493eb0d34b26ba041207521de63661948)
- [build: fetch the renderer's TV libraries from a pinned release](https://github.com/Viren070/AIOStreams/commit/de9dccd2d3c5c0b3243ccba2065595618c72cbcb)
- [feat(tizen): add a Tizen app that runs the web app in the renderer](https://github.com/Viren070/AIOStreams/commit/a03ef9ffe1bffe4f000c3cf6c095a9f6044ac1f1)
- [chore: add the Tizen app to the workspace](https://github.com/Viren070/AIOStreams/commit/12e4918dc82ba5b0d51b0504326f6626bacf4042)
- [feat(web): add tizen and webos hosts for the TV apps](https://github.com/Viren070/AIOStreams/commit/ff022d407ae397e357e5dcefab77f3476f73b864)
- [feat(web): hold the splash until the first page's skeletons and pictures are done](https://github.com/Viren070/AIOStreams/commit/896e3dd57fa6fbf589b539692a79c63c778b6f46)
- [feat(webos)!: add an LG app that runs the web app in the renderer](https://github.com/Viren070/AIOStreams/commit/32d2579de3e5b9472b502014b83060c0972622c8)
- [chore: add the LG app to the workspace](https://github.com/Viren070/AIOStreams/commit/adb3803239e6afb287b0529c925a286a324407d2)

[Compare da43479...8ef5bfb](https://github.com/Viren070/AIOStreams/compare/da43479...8ef5bfb)

---

## nightly-da43479 — 2026-12-16

- [fix(remuxdb): send the Dolby Vision compatibility id and drop attachment lists (#2173)](https://github.com/Viren070/AIOStreams/commit/16eb1b308aaae543fbc83344afdb5bb9231047a8)
- [chore(smart-tv): update the web app (#2158)](https://github.com/Viren070/AIOStreams/commit/d3aa87456576f5249fbc5657e166af3dcd5c6a3b)
- [chore(android): update the web app (#2159)](https://github.com/Viren070/AIOStreams/commit/7acc9f48743674f163de1d93c618d018c9bb06aa)
- [chore(desktop): update the web app (#2157)](https://github.com/Viren070/AIOStreams/commit/a0e53c7f5da6645375144673588a7d432f3e846a)
- [chore(l10n): update Catalan translation](https://github.com/Viren070/AIOStreams/commit/7ed20cc34975cf8fefd81b605b19a2d982808a9f)
- [chore(l10n): update Portuguese (Brazil) translation](https://github.com/Viren070/AIOStreams/commit/70ad05eaa1d21f1e50d8b3fcce027d6a29bed2f3)
- [chore(l10n): update Swedish translation](https://github.com/Viren070/AIOStreams/commit/8dd659311fbc2b7ab378ea7648b98b465d57e566)
- [chore(l10n): update Catalan translation](https://github.com/Viren070/AIOStreams/commit/40977e400b588587d28998645a2569ed0cc92283)
- [Merge pull request #2167 from Viren070/weblate-aiostreams-web-app](https://github.com/Viren070/AIOStreams/commit/d3bbb8c4a233bb009af1e245e1f63da69298a3b7)
- [chore(smart-tv): release 0.17.1 (#2174)](https://github.com/Viren070/AIOStreams/commit/3d506a8814f0e9f23e553336b3be04c48d7cd106)
- [chore(desktop): release 0.32.1 (#2175)](https://github.com/Viren070/AIOStreams/commit/da5426411f8c79942715a087e5e5daa766dad4c0)
- [chore(android): release 0.22.1 (#2161)](https://github.com/Viren070/AIOStreams/commit/8b526baf902bd4c5a58ea180c08f696ee5d759b0)
- [chore: release 2.39.2 (#2160)](https://github.com/Viren070/AIOStreams/commit/dace709f6f7390d0395cfed2e18812538961ee2c)
- [feat(presets): add IlCorsaroViola (#2101)](https://github.com/Viren070/AIOStreams/commit/da4347984501f7f32ce40e8e7ebaef008dcb1c54)

[Compare 70fe060...da43479](https://github.com/Viren070/AIOStreams/compare/70fe060...da43479)

---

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

