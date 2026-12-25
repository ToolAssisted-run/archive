**9:32 in-game time** on Ultra-Violence, MAP01–30. This revision saves eight scored seconds over our [verified 9:40 run](https://toolassisted.run/runs/M100243/) and ten over the [original 9:42 TAS](https://toolassisted.run/runs/M100037/). Jump to 9:48 in the video for MAP29, where six of the eight seconds come from.

### Changes since 9:40

| Map | 9:40 replay | 9:32 replay | Scored gain |
| --- | ---: | ---: | ---: |
| MAP22 · The Catacombs | 11.09 s | 10.97 s | 1 s |
| MAP27 · Monster Condo | 11.46 s | 10.80 s | 1 s |
| MAP29 · The Living End | 32.83 s | 26.97 s | 6 s |

On MAP22 an earlier rocket helps reach the exit on tic 384, one tic under 11 seconds. MAP23 needed new inputs to keep the barrel maneuver and recover the timing for the remaining maps. Its time stays at 17.97 seconds.

On MAP27 the BFG blast pushes a surviving Arch-vile toward the exit. It opens the door 20 tics earlier. Both versions bypass the red key.

On MAP29 the original TAS already used the gap jump. The new approach gets a Lost Soul and a Cacodemon into place sooner. The rocket blast on tic 729 kills the Lost Soul. Moving along the Cacodemon gives the player 60 units of eastward movement in one tic. The player lands on tic 742 and exits on tic 944, one tic under 27 seconds.

MAP30 keeps the [9:40 version’s](https://youtu.be/erZHD-NbPKA) three-rocket finish. The middle rocket hits the wall and changes when the Pain Elemental attacks. The second Lost Soul appears early enough for vertical autoaim to guide the last shot through the opening. MAP30 finishes in 19.86 seconds.

### Credits and tools

This builds on [almostmatt1 and Zero Master's 9:42 TAS](https://toolassisted.run/runs/M100037/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Their inputs are intact through MAP22 tic 191, including Zero-Master’s MAP08 glide. [almostmatt1’s original notes](https://raw.githubusercontent.com/ToolAssisted-run/archive/main/games/pc/doom-ii-hell-on-earth/runs/M100037/attachments/DoomworldSubmissionNotes.txt) describe their route and invite improvements.

I’m ChaseWNorton. I asked OpenAI Codex to optimize the run using my DOOM II v1.9 WAD. Codex wrote and ran input searches in an instrumented build of Chocolate Doom 3.1.1 and generated the revised inputs for MAP22, MAP23, MAP27, MAP29 and MAP30. The credits for almostmatt1 and Zero-Master cover their original work.

### Timing and playback

DOOM adds whole seconds per map, dropping each fractional part. The 10:42 recording includes those fractions, intermissions and the final score screen. It uses game sound effects with music disabled during playback. Expect rapid camera movement and flashing lights.

The 22,536-tic demo synced locally through MAP30 on stock DSDA-Doom 0.30.2 and Chocolate Doom 3.1.1. Both recorded the same 30 scored splits. Use DOOM2.WAD v1.9, MD5 `25e1459ca71d321525f84628f45ca8cd`. Save the movie as `doom2-932.lmp` and run `dsda-doom -iwad DOOM2.WAD -complevel 2 -noautoload -playdemo doom2-932.lmp`. Add `-warp 29` to fast-forward to The Living End.
