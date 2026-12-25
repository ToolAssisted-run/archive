MAP30 drops from 21.43 to 19.86 seconds, taking the full game from 9:42 to **9:40 in-game time**. Jump to 11:39 in the video for MAP30 and 11:52 for the extra rocket. The video includes rapid camera movement.

### Credits and tools

This builds on [almostmatt1 and Zero Master's 9:42 UV-Speed TAS (M100037)](https://toolassisted.run/runs/M100037/), shared through the archive under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Every input matches their demo through tic 279 of MAP30, including Zero-Master’s MAP08 glide. Their route already used Lost Souls for vertical autoaim. [almostmatt1’s notes](https://raw.githubusercontent.com/ToolAssisted-run/archive/main/games/pc/doom-ii-hell-on-earth/runs/M100037/attachments/DoomworldSubmissionNotes.txt) describe that setup and invite improvements.

I’m ChaseWNorton. I asked OpenAI Codex to improve the run using my DOOM II v1.9 WAD. Codex wrote and ran an input search in an instrumented build of Chocolate Doom 3.1.1 and generated the new movement, aim and shot timings. The revised inputs start on MAP30 tic 280. The credits for almostmatt1 and Zero-Master cover their original work.

### Why the extra rocket helps

The new chaingun timing gets the first Lost Soul out earlier. Of the three rockets, the first and third go toward the Icon. The middle shot hits the wall and boosts the player. It also changes when the Pain Elemental attacks. The second Lost Soul appears early enough for vertical autoaim to lift the last rocket through the opening.

| MAP30 event (tics) | Original | Revised |
| --- | --- | --- |
| First Lost Soul | 434 | 403 |
| Second Lost Soul | 518 | 463 |
| First boss hit | 549 | 523 |
| Killing hit | 631 | 577 |
| Level exit | 750 | 695 |

Removing only the fire input at tic 436 delayed the second Lost Soul to tic 628. The last rocket flew level and missed, leaving the boss with 128 HP. Both engines then recorded only 29 completed maps.

### Timing and playback

Both demos reach 9:21 after MAP29. Saving 55 tics at 35 Hz removes 1.57 seconds of gameplay. DOOM counts whole seconds per map, so the last map adds 19 seconds instead of 21. The input count includes intermissions. The video also includes screen wipes.

The full 22,764-tic replay synced locally in stock DSDA-Doom 0.30.2 and a clean build of Chocolate Doom 3.1.1. Use DOOM2.WAD v1.9, MD5 `25e1459ca71d321525f84628f45ca8cd`. Save the movie as `doom2-940.lmp` and run `dsda-doom -iwad DOOM2.WAD -complevel 2 -noautoload -playdemo doom2-940.lmp`. Add `-warp 30` to fast-forward to the changed level.
