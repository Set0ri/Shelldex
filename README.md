# ShellDex

Browse 103 companions for [GhostShell](https://github.com/Set0ri/GhostShell-OSS). The 90 downloads include HD editions of Mother and Kaajal. Builds with their offline versions can use the same entries to upgrade. A star marks one of the 44 starters. Each edition keeps a separate ID so existing saves can still open older editions.

On desktop, open **Shelldex → Browse packs**, select a shell and choose **Install**. Downloadable starters appear in **Starters** once installed. You can also save the matching ZIP in `Shelldex/zips/` beside the app checkout to install offline. The app reads [registry.json](registry.json), remembers the last valid catalog for offline browsing and verifies each download before installation.

Orbi Navy and Orbi Pink are separate characters. Orbi Navy has Classic and Blue Hour styles. Orbi Pink has Classic and Sugar Orbit. Each can be deployed independently.

[Brio · Lantern Ink](#shell-brio_lantern_ink) adds 114 actions and 229 transitions. It has its own starter slot and keeps the original Brio available.

[Kirby · Painted](#shell-kirby_painted) brings 114 actions to the starter collection. [Yor · Plugsuit HD](#shell-yor_plugsuit_hd) joins under her original HD ID. Her classic action set is still under review.

[Mote · Ginkgo](#shell-mote_ginkgo) brings a porcelain shell and a copper winding key to 114 actions and 229 transitions. You can keep [Mote](#shell-mote_24fps) and Ginkgo installed together.

## Register a community shell

Add one entry to `shells` and update `count`. Use a permanent lowercase slug, its `_shimeji` ID, a name, creator, artwork terms, byte size and SHA-256. Link the ZIP to a pinned commit in this repository or a release asset. Use the same registration process for every rendering style and action profile. Keep private artwork and unpublished downloads out of the public registry.

For multiple styles of one character, set the same `family` and a distinct `variation` on each entry, including built-in editions. Use separate families for different characters.

The same file includes the `included` records for companions already shipped with GhostShell. These have stable IDs and no download URLs. The count covers the installable records so earlier apps can still read this file. For a default roster entry, set `starter` and a unique, consecutive `starterOrder`. Keep the download URLs in the version 1 feed compatible with clients using the former repository name. Use the current repository name in links for readers. Update the checksums and review list, then run `python3 verify.py`. Pass a directory containing the release ZIPs to check those files too.

The [review list](review.json) tracks playback review separately from availability. The 17 [new arrivals](https://github.com/Set0ri/Shelldex/releases/tag/shells-2026.12.17) have passed archive and installation checks. Previous editions remain in the [archive](archive/registry.json).

[Playback pending](#playback-pending-16) · [Approved](#approved-27) · [Needs work](#needs-work-59) · [To do](#to-do-1) · [Artwork terms](#credits-and-terms)

[![All 103 shells, including 13 built-in exclusives and 90 community downloads](shelldex.png)](shelldex.png)

Find a portrait by number in the tables below. Select the file size to download the shell.

## Credits and terms

Read each pack’s author and license in the registry and its manifest. Packs marked **Custom / Local BYO** retain their individual terms. Their inclusion here grants no additional reuse rights. The collection license applies only to material released under it.

## Playback pending (16)

| Shell | ID | Review | Install |
| --- | --- | --- | --- |
| 17 · ★ Black Nika | <a id="shell-black_nika_4x"></a>`black_nika_4x` | 115 actions | [302.2 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/black_nika_4x.zip) |
| 20 · ★ C.C. · Lily & Pilot | <a id="shell-cc_paper_lily_3x"></a>`cc_paper_lily_3x` | 114 actions | [197.6 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/cc_paper_lily_3x.zip) |
| 28 · ★ Cyber TA · Clover | <a id="shell-cyber_ta_v12b_3x"></a>`cyber_ta_v12b_3x` | 114 actions | [75.1 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/cyber_ta_v12b_3x.zip) |
| 29 · ★ Ekko · Firelight | <a id="shell-ekko_firelight_3x"></a>`ekko_firelight_3x` | 114 actions | [83.3 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/ekko_firelight_3x.zip) |
| 39 · ★ Gojo · Infinity | <a id="shell-gojo_infinity_3x"></a>`gojo_infinity_3x` | 114 actions | [72.9 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/gojo_infinity_3x.zip) |
| 43 · ★ Ignis · Papercraft | <a id="shell-ignis_papercraft_3x"></a>`ignis_papercraft_3x` | 114 actions | [295.8 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/ignis_papercraft_3x.zip) |
| 57 · ★ Makima | <a id="shell-makima_24fps"></a>`makima_24fps` | 114 actions | [155.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/makima_24fps.zip) |
| 61 · ★ Mote | <a id="shell-mote_24fps"></a>`mote_24fps` | 114 actions | [266.9 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/mote_24fps.zip) |
| 64 · ★ Nami · East Blue | <a id="shell-nami_east_blue_3x"></a>`nami_east_blue_3x` | 114 actions | [102.8 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/nami_east_blue_3x.zip) |
| 65 · ★ Nami · Scarlet | <a id="shell-nami_scarlet_3x"></a>`nami_scarlet_3x` | 114 actions | [91.3 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/nami_scarlet_3x.zip) |
| 66 · ★ Nami · Sunwash | <a id="shell-nami_sunwash_3x"></a>`nami_sunwash_3x` | 114 actions | [95.8 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/nami_sunwash_3x.zip) |
| 67 · ★ Nezuko · Chopper light | <a id="shell-nezuko_snow_blossom_3x"></a>`nezuko_snow_blossom_3x` | 114 actions | [104.2 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/nezuko_snow_blossom_3x.zip) |
| 70 · ★ Olo | <a id="shell-olo_24fps"></a>`olo_24fps` | 114 actions | [284.6 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/olo_24fps.zip) |
| 77 · ★ Reze · Paper Eclipse | <a id="shell-reze_paper_violet_3x"></a>`reze_paper_violet_3x` | 114 actions | [85.4 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/reze_paper_violet_3x.zip) |
| 90 · ★ Starlight Witch · Paper Astrolabe | <a id="shell-starlight_witch_paper_3x"></a>`starlight_witch_paper_3x` | 114 actions | [95.1 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/starlight_witch_paper_3x.zip) |
| 102 · ★ Yoruichi · Sunset arc | <a id="shell-yoruichi_sunset_arc_3x"></a>`yoruichi_sunset_arc_3x` | 122 actions | [92.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/yoruichi_sunset_arc_3x.zip) |

## Approved (27)

| Shell | ID | Review | Install |
| --- | --- | --- | --- |
| 18 · ★ Brio | <a id="shell-brio_24fps"></a>`brio_24fps` | 114 actions | [294.0 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.17/brio_24fps.zip) |
| 19 · ★ Brio · Lantern Ink | <a id="shell-brio_lantern_ink"></a>`brio_lantern_ink` | 114 actions + 229 transitions | [319.7 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.24/brio_lantern_ink.zip) |
| 23 · ★ Chopper · ShellLoom HD v2 | <a id="shell-chopper_lit_hd_v2"></a>`chopper_lit_hd_v2` | 110/110 required actions | [44.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/chopper_lit_hd_v2.zip) |
| 33 · ★ Eris | <a id="shell-ruby_pastoral_hd"></a>`ruby_pastoral_hd` | 110/110 required actions | [805.3 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/ruby_pastoral_hd.zip) |
| 02 · ★ Ghost | <a id="shell-ghostshell_ghost"></a>`ghostshell_ghost` | Classic moves | built-in |
| 01 · ★ GhostShell | <a id="shell-ghostshell"></a>`ghostshell` | Classic moves | built-in |
| 41 · ★ Hina | <a id="shell-viper_lantern_3x"></a>`viper_lantern_3x` | 110/110 required actions | [68.7 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/viper_lantern_3x.zip) |
| 45 · ★ Kaajal | <a id="shell-kaajal"></a>`kaajal` | 118 actions · 5,320 frames | [281.4 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.19/kaajal.zip) |
| 46 · ★ Kaori · Ember Koi | <a id="shell-kaori_pastoral_3x"></a>`kaori_pastoral_3x` | 110/110 required actions | [59.3 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/kaori_pastoral_3x.zip) |
| 48 · ★ Korra · Stormglass | <a id="shell-korra_stormglass_4x"></a>`korra_stormglass_4x` | Reviewed HD edition | [128.2 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/korra_stormglass_4x.zip) |
| 53 · ★ Luffy · Gear 5 Reed Pen | <a id="shell-luffy_gear5_reed_6x"></a>`luffy_gear5_reed_6x` | Reviewed HD edition | [192.7 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/luffy_gear5_reed_6x.zip) |
| 54 · ★ Luffy · Gear 5 Toon | <a id="shell-luffy_gear5_toon_6x"></a>`luffy_gear5_toon_6x` | Reviewed HD edition | [375.4 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/luffy_gear5_toon_6x.zip) |
| 55 · ★ Luffy · ShellLoom HD v2 | <a id="shell-luffy_reed_hd_v2"></a>`luffy_reed_hd_v2` | 110/110 required actions | [43.0 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/luffy_reed_hd_v2.zip) |
| 59 · ★ Milk | <a id="shell-milk_pastoral_hd"></a>`milk_pastoral_hd` | 67/67 required actions | [943.1 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/milk_pastoral_hd.zip) |
| 47 · ★ Kirby · Painted | <a id="shell-kirby_painted"></a>`kirby_painted` | 114 actions · 5,416 frames | [249.8 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.26/kirby_painted.zip) |
| 62 · ★ Mote · Ginkgo | <a id="shell-mote_ginkgo"></a>`mote_ginkgo` | 114 actions + 229 transitions | [247.6 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.25/mote_ginkgo.zip) |
| 63 · ★ Mother | <a id="shell-mother"></a>`mother` | 114 actions · 5,128 frames | [163.0 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.19/mother.zip) |
| 69 · ★ Oden | <a id="shell-nightlight_pastoral_hd"></a>`nightlight_pastoral_hd` | 67/67 required actions | [975.0 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/nightlight_pastoral_hd.zip) |
| 03 · ★ Orbi Navy | <a id="shell-orbi_navy"></a>`orbi_navy` | Classic moves | built-in |
| 71 · ★ Orbi Navy · Blue Hour | <a id="shell-orbi_navy_3x"></a>`orbi_navy_3x` | 110/110 required actions | [53.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/orbi_navy_3x.zip) |
| 04 · ★ Orbi Pink | <a id="shell-orbi_pink"></a>`orbi_pink` | Classic moves | built-in |
| 72 · ★ Orbi Pink · Sugar Orbit | <a id="shell-orbi_pink_3x"></a>`orbi_pink_3x` | 110/110 required actions | [53.8 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/orbi_pink_3x.zip) |
| 75 · ★ Raven · Cut Paper | <a id="shell-raven_paper_4x"></a>`raven_paper_4x` | 110/110 required actions | [180.1 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/raven_paper_4x.zip) |
| 78 · ★ Rubber Pirate | <a id="shell-rubber_pirate"></a>`rubber_pirate` | Classic moves | [6.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/rubber_pirate.zip) |
| 85 · ★ Shadow Wolf · Kuro Okami | <a id="shell-shadow_wolf_3x"></a>`shadow_wolf_3x` | Reviewed HD edition | [90.1 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/shadow_wolf_3x.zip) |
| 95 · ★ Toko | <a id="shell-aria_reef_3x"></a>`aria_reef_3x` | 110/110 required actions | [79.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/aria_reef_3x.zip) |
| 12 · ★ Toko Classic | <a id="shell-aria"></a>`aria` | Classic moves | built-in |
| 103 · ★ Zero Two · ShellLoom HD v2 | <a id="shell-zero_two_mesh_hd_v2"></a>`zero_two_mesh_hd_v2` | 110/110 required actions | [41.7 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/zero_two_mesh_hd_v2.zip) |

## Needs work (59)

| Shell | ID | Review | Install |
| --- | --- | --- | --- |
| 05 · Antigravity | <a id="shell-antigravity"></a>`antigravity` | 12/110 required actions | built-in |
| 14 · Antigravity · Starfall | <a id="shell-antigravity_3x"></a>`antigravity_3x` | Awaiting review | [119.6 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/antigravity_3x.zip) |
| 15 · Automata Blade | <a id="shell-automata_blade"></a>`automata_blade` | Remake queued | [43.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/automata_blade.zip) |
| 16 · Bamboo Guardian | <a id="shell-bamboo_guardian"></a>`bamboo_guardian` | Remake queued | [8.2 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/bamboo_guardian.zip) |
| 21 · Candy Reindeer | <a id="shell-candy_reindeer"></a>`candy_reindeer` | Remake queued | [2.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/candy_reindeer.zip) |
| 22 · Carmine Pilot | <a id="shell-carmine_pilot"></a>`carmine_pilot` | Awaiting review | [16.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/carmine_pilot.zip) |
| 24 · Chronobreak Scout | <a id="shell-chronobreak_scout"></a>`chronobreak_scout` | Remake queued | [1.1 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/chronobreak_scout.zip) |
| 25 · Cola Cyborg | <a id="shell-cola_cyborg"></a>`cola_cyborg` | Remake queued | [1.8 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/cola_cyborg.zip) |
| 26 · Cozy Hoodie Chibi | <a id="shell-cozy_hoodie_chibi"></a>`cozy_hoodie_chibi` | Awaiting review | [4.5 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/cozy_hoodie_chibi.zip) |
| 27 · Crimson Ace | <a id="shell-crimson_ace"></a>`crimson_ace` | Remake queued | [37.9 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/crimson_ace.zip) |
| 06 · Cyber Ta | <a id="shell-cyber_ta"></a>`cyber_ta` | Awaiting review | built-in |
| 07 · Cyra | <a id="shell-cyra"></a>`cyra` | Awaiting review | built-in |
| 30 · Elastic Captain | <a id="shell-elastic_captain"></a>`elastic_captain` | Remake queued | [31.4 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/elastic_captain.zip) |
| 31 · Elemental Champion | <a id="shell-elemental_champion"></a>`elemental_champion` | Older edition | [24.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/elemental_champion.zip) |
| 32 · Emerald Empress | <a id="shell-emerald_empress"></a>`emerald_empress` | Remake queued | [42.1 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/emerald_empress.zip) |
| 34 · Flame Chef | <a id="shell-flame_chef"></a>`flame_chef` | Remake queued | [1.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/flame_chef.zip) |
| 35 · Flash Goddess | <a id="shell-flash_goddess"></a>`flash_goddess` | Remake queued | [27.1 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/flash_goddess.zip) |
| 36 · Flora Archaeologist | <a id="shell-flora_archaeologist"></a>`flora_archaeologist` | Remake queued | [1.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/flora_archaeologist.zip) |
| 37 · Forest Automaton | <a id="shell-forest_automaton"></a>`forest_automaton` | Awaiting review | [1.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/forest_automaton.zip) |
| 38 · Gilded Stateswoman | <a id="shell-gilded_stateswoman"></a>`gilded_stateswoman` | Remake queued | [7.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/gilded_stateswoman.zip) |
| 40 · Hex Sheriff | <a id="shell-hex_sheriff"></a>`hex_sheriff` | Awaiting review | [6.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/hex_sheriff.zip) |
| 08 · Hina Classic | <a id="shell-viper"></a>`viper` | Awaiting review | built-in |
| 42 · Horned Darling | <a id="shell-horned_darling"></a>`horned_darling` | Awaiting review | [1.4 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/horned_darling.zip) |
| 09 · Ignis | <a id="shell-ignis"></a>`ignis` | 18/110 required actions | built-in |
| 44 · Impact Brawler | <a id="shell-impact_brawler"></a>`impact_brawler` | Awaiting review | [4.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/impact_brawler.zip) |
| 10 · Kaori | <a id="shell-kaori"></a>`kaori` | Awaiting review | built-in |
| 49 · Lavender Fist | <a id="shell-lavender_fist"></a>`lavender_fist` | Remake queued | [2.0 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/lavender_fist.zip) |
| 50 · Limitless Sorcerer | <a id="shell-limitless_sorcerer"></a>`limitless_sorcerer` | Remake queued | [1.1 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/limitless_sorcerer.zip) |
| 51 · Loose Cannon | <a id="shell-loose_cannon"></a>`loose_cannon` | Awaiting review | [7.4 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/loose_cannon.zip) |
| 52 · Lucy · ShellLoom HD | <a id="shell-lucy_netrunner_hd"></a>`lucy_netrunner_hd` | 38/110 required actions | [57.0 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/lucy_netrunner_hd.zip) |
| 56 · Lunar Lounger | <a id="shell-lunar_lounger"></a>`lunar_lounger` | Awaiting review | [65.7 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/lunar_lounger.zip) |
| 58 · Masked Tactician | <a id="shell-masked_tactician"></a>`masked_tactician` | Remake queued | [44.4 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/masked_tactician.zip) |
| 60 · Moon Guardian | <a id="shell-moon_guardian"></a>`moon_guardian` | Remake queued | [2.7 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/moon_guardian.zip) |
| 68 · Ocean Paladin | <a id="shell-ocean_paladin"></a>`ocean_paladin` | Remake queued | [2.2 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/ocean_paladin.zip) |
| 73 · Plugsuit Pilot Zero | <a id="shell-plugsuit_pilot_zero"></a>`plugsuit_pilot_zero` | Remake queued | [28.9 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/plugsuit_pilot_zero.zip) |
| 74 · Prism Netrunner | <a id="shell-prism_netrunner"></a>`prism_netrunner` | Awaiting review | [27.8 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/prism_netrunner.zip) |
| 76 · ★ Raven · Gothic Etching | <a id="shell-raven_etching_4x"></a>`raven_etching_4x` | Awaiting review | [183.0 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/raven_etching_4x.zip) |
| 79 · Ruby Idol | <a id="shell-ruby_idol"></a>`ruby_idol` | Remake queued | [1.2 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/ruby_idol.zip) |
| 80 · Scarlet Duelist | <a id="shell-scarlet_duelist"></a>`scarlet_duelist` | Remake queued | [14.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/scarlet_duelist.zip) |
| 81 · Serpent Duelist | <a id="shell-serpent_duelist"></a>`serpent_duelist` | Awaiting review | [42.9 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/serpent_duelist.zip) |
| 82 · Serpent Heiress | <a id="shell-serpent_heiress"></a>`serpent_heiress` | Remake queued | [15.8 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/serpent_heiress.zip) |
| 83 · Shadow Mystic | <a id="shell-shadow_mystic"></a>`shadow_mystic` | Awaiting review | [30.8 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/shadow_mystic.zip) |
| 84 · Shadow Wolf | <a id="shell-shadow_wolf"></a>`shadow_wolf` | Older edition | [17.5 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/shadow_wolf.zip) |
| 86 · Skate Cadet | <a id="shell-skate_cadet"></a>`skate_cadet` | Awaiting review | [1.2 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/skate_cadet.zip) |
| 87 · Slingshot Inventor | <a id="shell-slingshot_inventor"></a>`slingshot_inventor` | Remake queued | [2.0 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/slingshot_inventor.zip) |
| 88 · Soul Bard | <a id="shell-soul_bard"></a>`soul_bard` | Remake queued | [1.3 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/soul_bard.zip) |
| 89 · Spatial Surgeon | <a id="shell-spatial_surgeon"></a>`spatial_surgeon` | Remake queued | [6.1 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/spatial_surgeon.zip) |
| 11 · Starlight Witch | <a id="shell-starlight_witch"></a>`starlight_witch` | Awaiting review | built-in |
| 91 · Steam Brawler | <a id="shell-steam_brawler"></a>`steam_brawler` | Awaiting review | [16.4 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/steam_brawler.zip) |
| 92 · Steam Bruiser | <a id="shell-steam_bruiser"></a>`steam_bruiser` | Awaiting review | [16.4 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/steam_bruiser.zip) |
| 93 · Sun Liberator | <a id="shell-sun_liberator"></a>`sun_liberator` | Older edition | [39.9 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/sun_liberator.zip) |
| 94 · Thorn Assassin | <a id="shell-thorn_assassin"></a>`thorn_assassin` | Awaiting review | [28.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/thorn_assassin.zip) |
| 96 · Triple Blade Wanderer | <a id="shell-triple_blade_wanderer"></a>`triple_blade_wanderer` | Remake queued | [1.5 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/triple_blade_wanderer.zip) |
| 13 · Vesper | <a id="shell-vesper"></a>`vesper` | Awaiting review | built-in |
| 97 · Vocal Cyber Idol | <a id="shell-vocal_cyber_idol"></a>`vocal_cyber_idol` | Remake queued | [15.9 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/vocal_cyber_idol.zip) |
| 98 · Weather Navigator | <a id="shell-weather_navigator"></a>`weather_navigator` | Remake queued | [1.6 MB](https://raw.githubusercontent.com/Set0ri/Shelldex/d26941fc8701a7caf29fa01bd137825b444037b1/zips/weather_navigator.zip) |
| 99 · ★ Yor · Plugsuit HD | <a id="shell-yor_plugsuit_hd"></a>`yor_plugsuit_hd` | 38/110 required actions | [59.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/yor_plugsuit_hd.zip) |
| 100 · Yor · ShellLoom-latest | <a id="shell-yor_plugsuit"></a>`yor_plugsuit` | Awaiting review | [58.5 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/yor_plugsuit.zip) |
| 101 · Yor · Thorn Princess HD | <a id="shell-yor_thorn_dress_hd"></a>`yor_thorn_dress_hd` | 38/110 required actions | [14.4 MB](https://github.com/Set0ri/Shelldex/releases/download/shells-2026.12.15/yor_thorn_dress_hd.zip) |

## To do (1)

| Shell | ID | Review | Install |
| --- | --- | --- | --- |
| Lisa | `spotlight_dancer` | Remake | planned |
