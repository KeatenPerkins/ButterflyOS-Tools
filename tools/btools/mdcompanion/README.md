**Experimental for RG DS+** with ButterflyOS support for the Butterfly3DS graphics handoff. No optional Butterfly3DS download is required.

Open **Tools → Y Add Tools**, refresh, install **MD Companion**, then open it from Tools. Put your own Mega Drive or Genesis games in `megadrive` or `genesis` under your ROMs directory. Try an extracted .md file. Supported games add maps, status panels or touch controls to the lower screen. We tested Sonic the Hedgehog 2 on one RG DS+.

Use **A** to choose, **B** to go back and **Select** for the menu. Upstream lists Select + R1 to save a state and Select + L1 to load one. Save in-game and allow a few seconds before exiting. Saves and settings live separately in `/storage/.config/butterflyos/mdcompanion/`. Removing the app leaves this folder in place.

Built around the unmodified [MD Companion 0.71 ARM64 executable](https://github.com/MDCompanion/md-companion/releases/tag/v0.71) by the MD Companion authors, GPL-3.0-only. The upstream source and ButterflyOS launcher are attached. No games included.
