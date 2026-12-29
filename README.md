# ButterflyOS Tools

Optional apps and emulator updates for ButterflyOS.

- **[MD Companion](tools/btools/mdcompanion)** (experimental, RG DS+) adds a second screen with game-specific maps, status panels and touch controls for supported Mega Drive / Genesis games.
- **[Butterfly3DS 0.3.4](https://github.com/KeatenPerkins/ButterflyOS-Tools/releases/tag/btools-peel-0.3.4)** updates [Peel](https://github.com/ievy3/Peel/releases/tag/v0.3.4) on RG DS+. [ButterflyOS integration](https://github.com/KeatenPerkins/butterflyOS-RGDS/tree/c5a58eb951089cafd94c3ea1c6715d95b65d8535/tools/peel)
- **Blink:** Copy or trade Pokemon between compatible saves and replay supported gifts and events.
- **Bdex:** Build a collection from your saves, inspect Pokemon, and browse your collection through a read-only local website.
- **Bslap:** In-game trading and battling between nearby compatible ButterflyOS handhelds.
- **[PokéDaisy 1.7.205](https://github.com/KeatenPerkins/ButterflyOS-Tools/releases/tag/btools-pokedaisy-1.7.205)** adds a dual-screen Pokémon companion for supported Gen 1–5 games on RG DS+. Check the [Linux compatibility guide](https://pokedaisy.com/docs/linux/) for game and region coverage.

## PokéDaisy on RG DS+

Use your own games in the usual GB, GBC, GBA and NDS folders. Save in-game and back up your saves before editing or updating. Open **Tools → Edit EVs** inside PokéDaisy for Gen 3–5. Tap a Gen 1 or 2 TM or HM in the bag to check what it teaches and see move stats.

**M + Start** returns from a game to the library. Press it again or press **B** at the main game list to exit. **X** opens game options. During play use **M + X** for the menu, **M + R1** for fast-forward, **M + R2** to save a state and **M + L1** to load it.

## Add a tool

Connect to Wi-Fi and open **Tools → Y Add Tools**. Refresh the list, select a tool and confirm **Add Tool** or **Update**. Installed apps appear in Tools. Emulator updates apply when launching games.

Installed tools can be updated, rolled back or removed. Close the app and its
web viewer first. Removal preserves saves, collections, settings and sprite
caches. Updating a tool does not require downloading another OS image.

## Supported downloads

The catalog offers platform-specific packages for **RG DS Plus** and **Miyoo Flip**.
The installer selects the matching package automatically. PokéDaisy is offered
for RG DS Plus.

On RG DS Plus, Blink 0.1.8, Bdex 0.1.4, and Bslap 0.1.12 use the top display
for the tool and the lower display for its artwork. Refresh Add Tools and
select the update for each installed tool. The matching Flip releases retain
the previous Flip code and assets.

See [ButterflyOS for Miyoo Flip](https://github.com/KeatenPerkins/butterflyOS)
for the Flip OS.

## Downloads and verification

The latest release contains a signed catalog, app archives, catalog icons,
SHA-256 checksums and a corresponding-source archive. The installer verifies
the catalog signature, device requirements and each package before activating
it. Older downloaded code is retained for rollback. Installed apps work offline;
adding and updating apps requires Internet access.

The stable catalog address is:
`https://github.com/KeatenPerkins/ButterflyOS-Tools/releases/latest/download/catalog.json`

App download links within that catalog are pinned to a specific release. The
catalog uses GitHub's [documented latest-asset URL](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases).
No GitHub account or personal token is needed on the handheld.

## Game data and limitations

No commercial game ROMs, player saves, Pokemon sprite caches or private account
credentials are included. Sprites come from a matching ROM supplied by the user.
Blink and Bdex edit save data; Bslap uses in-game links. Supported languages,
revisions, game eligibility restrictions and link backends still apply. A common
app version does not guarantee compatibility with arbitrary emulator builds.

Back up important saves. Code rollback does not undo a database migration or
changes made to a save during play. Gen 3 Bslap room exits can report a
communication error if both players independently start leaving; better results
have been observed when one player initiates and the other follows the dialogue.

## Source and licensing

`overlay/` contains the application source and native build recipes. `tools/btools/`
contains the package builder and catalog tools. Releases additionally carry the
upstream source archives, patches and build configuration records used for the
included native components.

Original ButterflyOS software is GPL-2.0-or-later where marked. Third-party
components retain their own licenses. Full notices and license texts are in
`overlay/projects/ROCKNIX/packages/misc/butterflyos-pokemon/licenses/`; official
ButterflyOS branding has separate terms there. This project is not affiliated
with Nintendo, Game Freak or The Pokemon Company.
