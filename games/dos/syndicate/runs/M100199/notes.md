The year is 2096 -- trillion-dollar corporations trying to dominate the world using cyborg agents: humanoids with mechanical and biological improvements.

The year is 2026 -- trillion-dollar corporations trying to dominate the world provide AI agents that can play the cyborg agents as fast as possible.

# AI Summary

# Syndicate (DOS) "100%" in 53:50.455 (51,454 frames)

- **Emulator:** Chimera (Windows build 8de001f) with the SyndicatFX core, commit aec6f02 (package SHA-1
  82A6127F0AF21E5CF339A1E558CF7543730E8458), settings: language English, sound Sound Blaster. SyndicatFX is a port of
  the DOS game built from a disassembly of its `MAIN.EXE`; one core step is one pass of the game loop (1/16 s in play,
  longer for some menu animations). Firmware: the game's 438 data files (SHA-1s recorded in the project).
- **Movie file:** `syndicate-53m50s455.chimeraProject`: 52,752 frames, from power-on to the main menu after the
  game-won sequence. The time counts frames 0 to 51,453: power-on to the Space that ends the 50th mission, the game's
  own win. The movie's later input (a key during the closing animation, which this core needs to leave it) is not
  timed. All times here are real time: the sum of the steps' own lengths.
- **Improves on:** PercyPrune's real-time record "100% Cycles Fixed @ 50k" (DOSBox, 2026-05-03), 2:15:04.20 on
  LiveSplit, whose timer starts on F2 BEGIN MISSION. Counted the same way (F2 at frame 83 to the end of the 50th
  mission) this movie takes 53:44.890: **1:21:19.310 faster**.
- **Goals:** all 50 territories (the game ends with its own win); fastest real time; no cheat codes (the
  company-name codes) and no developer keys (the R+E+S combination); every other mechanism of the game allowed,
  including giving agents up where that is faster (Kenya, Yukon).

## What we did

- **Tools.** A knowledge base of the game built from the disassembly of the original `MAIN.EXE` and the SyndicatFX
  sources (people's behaviour, walking and cars, weapons, mission objectives, the economy), and a headless lab on the
  exact core: every mission was routed there with memory reads, deterministic replays and walk, beam and reach
  models, then checked by replaying the whole movie.
- **The hunters' target.** The rival syndicates' agents hunt the least-armed agent of ours and keep that target; a
  decoy holding an energy shield draws them where we want them, and guards hold their fire at a shield holder. Most
  of the late missions are built on this: one agent baits, the other works.
- **Lasers through crowds.** A laser beam passes through every person on its line: one beam took 22 rival agents in
  Far East (they stood on the shielded decoy).
- **Guards and police.** They react only within a fixed reach (7.06 tiles for most guards) and many only on their
  scan turns; approaches and shots were planned outside that reach or between scans.
- **Highlights.** Peru (18 turns, 1.2 s): one laser shot from the helipad through the tunnel's ramp tile. Mid West
  (183 turns, 11.5 s): the decoy draws the targets into a corner, then one beam from the door. Atlantic Accelerator
  (888 turns, 55.5 s): 34 of the 56 rival agents fall in the first 208 turns as they come for the shielded
  decoy; the rest walk a loop round the west whose course depends only on where the decoy stands, so a planner placed
  every remaining shot on it (doubles and a triple where the loop crosses itself).
- **Menus.** Research and purchases follow the route (Legs V3, energy shields, lasers; Arms V2 at the end so one
  agent carries seven lasers); taxes are cut only where a territory would otherwise revolt before the game is won.

## Territory by territory

Our order is the record's with two territories swapped: Alaska 10th (the record's 30th) and Far East 30th (the record's 10th). Each row is one territory: its menus (from the
previous mission's end; the first from F2) and its mission, as real time. The
record's times are measured on its video at 0.25 s; ours come from the replay's step lengths. TAS turns: the turns
the game played in the mission by its own counter, which keeps counting for a turn or two after the objectives are
met. The record's rows add up to 8104.61 s against its LiveSplit 8104.20 s, and ours stop 0.062 s
before the timed end, so the table's total gain (1:21:19.783) is 0.47 s above
the official difference (1:21:19.310).

| # | Territory | Record # | Record: menus + mission (s) | of it mission (s) | TAS: menus + mission (s) | of it mission (s) | TAS turns | Gain (s) | Running total |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Western Europe | 1 | 52.11 | 28.50 | 21.906 | 9.974 | 159 | +30.20 | 0:30.2 |
| 2 | Scandinavia | 2 | 98.00 | 86.25 | 63.086 | 51.474 | 823 | +34.91 | 1:05.1 |
| 3 | Central Europe | 3 | 63.25 | 46.75 | 41.524 | 29.913 | 478 | +21.73 | 1:26.8 |
| 4 | Eastern Europe | 4 | 70.00 | 48.25 | 32.085 | 21.288 | 340 | +37.91 | 2:04.8 |
| 5 | Urals | 5 | 103.50 | 79.25 | 49.710 | 38.912 | 622 | +53.79 | 2:58.5 |
| 6 | Siberia | 6 | 248.50 | 207.50 | 107.029 | 94.851 | 1517 | +141.47 | 5:20.0 |
| 7 | Mongolia | 7 | 309.25 | 271.00 | 109.387 | 98.226 | 1571 | +199.86 | 8:39.9 |
| 8 | Kazakhstan | 8 | 147.75 | 111.50 | 82.959 | 69.663 | 1114 | +64.79 | 9:44.7 |
| 9 | Kamchatka | 9 | 198.75 | 163.25 | 76.338 | 59.225 | 947 | +122.41 | 11:47.1 |
| 10 | Alaska | 30 | 93.00 | 56.00 | 91.143 | 73.412 | 1174 | +1.86 | 11:48.9 |
| 11 | China | 11 | 183.50 | 149.00 | 73.586 | 59.226 | 947 | +109.91 | 13:38.9 |
| 12 | Pacific Rim | 12 | 132.50 | 116.00 | 45.901 | 35.101 | 561 | +86.60 | 15:05.5 |
| 13 | Indonesia | 13 | 180.75 | 150.25 | 63.218 | 52.039 | 832 | +117.53 | 17:03.0 |
| 14 | Northern Territories | 14 | 133.00 | 89.50 | 52.153 | 40.475 | 647 | +80.85 | 18:23.8 |
| 15 | Western Australia | 15 | 97.75 | 73.75 | 45.395 | 33.225 | 531 | +52.35 | 19:16.2 |
| 16 | New South Wales | 16 | 527.25 | 495.00 | 79.355 | 62.414 | 998 | +447.90 | 26:44.1 |
| 17 | India | 17 | 126.50 | 87.50 | 35.705 | 23.913 | 382 | +90.79 | 28:14.9 |
| 18 | Iran | 18 | 59.00 | 40.75 | 30.964 | 18.851 | 301 | +28.04 | 28:42.9 |
| 19 | Iraq | 19 | 119.50 | 98.75 | 32.280 | 20.041 | 320 | +87.22 | 30:10.1 |
| 20 | Libya | 20 | 53.50 | 38.25 | 33.344 | 21.039 | 336 | +20.16 | 30:30.3 |
| 21 | Algeria | 21 | 380.50 | 354.50 | 115.841 | 100.289 | 1604 | +264.66 | 34:55.0 |
| 22 | Mauritania | 22 | 205.50 | 157.75 | 78.038 | 59.225 | 947 | +127.46 | 37:02.4 |
| 23 | Sudan | 23 | 97.00 | 66.50 | 31.713 | 18.913 | 302 | +65.29 | 38:07.7 |
| 24 | Nigeria | 24 | 126.00 | 107.00 | 59.086 | 48.289 | 772 | +66.91 | 39:14.6 |
| 25 | Arabia | 25 | 204.75 | 186.75 | 64.646 | 52.600 | 841 | +140.10 | 41:34.7 |
| 26 | Zaire | 26 | 222.25 | 187.50 | 101.961 | 90.414 | 1446 | +120.29 | 43:35.0 |
| 27 | Kenya | 27 | 238.50 | 204.00 | 29.779 | 13.601 | 217 | +208.72 | 47:03.7 |
| 28 | Mozambique | 28 | 93.75 | 51.00 | 48.775 | 37.226 | 595 | +44.98 | 47:48.7 |
| 29 | South Africa | 29 | 141.25 | 121.25 | 96.041 | 78.350 | 1253 | +45.21 | 48:33.9 |
| 30 | Far East | 10 | 137.75 | 114.25 | 80.404 | 62.413 | 998 | +57.35 | 49:31.3 |
| 31 | Northwest Territories | 31 | 255.50 | 227.00 | 63.518 | 46.975 | 751 | +191.98 | 52:43.2 |
| 32 | Northeast Territories | 32 | 265.25 | 206.75 | 57.463 | 44.413 | 710 | +207.79 | 56:11.0 |
| 33 | Greenland | 33 | 141.50 | 112.00 | 76.924 | 57.850 | 925 | +64.58 | 57:15.6 |
| 34 | Yukon | 34 | 166.50 | 135.50 | 81.901 | 62.225 | 995 | +84.60 | 58:40.2 |
| 35 | California | 35 | 221.50 | 202.25 | 73.716 | 61.414 | 982 | +147.78 | 1:01:08.0 |
| 36 | Rockies | 36 | 206.00 | 168.25 | 119.291 | 99.039 | 1584 | +86.71 | 1:02:34.7 |
| 37 | Mid West | 37 | 43.25 | 24.00 | 24.019 | 11.476 | 183 | +19.23 | 1:02:53.9 |
| 38 | New England | 38 | 201.50 | 169.25 | 31.642 | 19.538 | 312 | +169.86 | 1:05:43.8 |
| 39 | Newfoundland | 39 | 167.75 | 140.50 | 67.904 | 50.726 | 811 | +99.85 | 1:07:23.6 |
| 40 | Colorado | 40 | 69.75 | 34.50 | 33.458 | 15.288 | 244 | +36.29 | 1:07:59.9 |
| 41 | Southern States | 41 | 61.50 | 34.00 | 29.333 | 17.101 | 273 | +32.17 | 1:08:32.1 |
| 42 | Mexico | 42 | 152.50 | 69.50 | 62.893 | 48.539 | 776 | +89.61 | 1:10:01.7 |
| 43 | Colombia | 43 | 407.25 | 361.00 | 193.833 | 176.976 | 2831 | +213.42 | 1:13:35.1 |
| 44 | Peru | 44 | 65.75 | 34.25 | 21.216 | 1.164 | 18 | +44.53 | 1:14:19.6 |
| 45 | Venezuela | 45 | 50.75 | 25.00 | 25.208 | 12.602 | 201 | +25.54 | 1:14:45.2 |
| 46 | Brazil | 46 | 142.00 | 125.75 | 60.210 | 48.351 | 773 | +81.79 | 1:16:07.0 |
| 47 | Paraguay | 47 | 45.25 | 26.25 | 25.954 | 11.350 | 181 | +19.30 | 1:16:26.3 |
| 48 | Uruguay | 48 | 135.50 | 118.00 | 58.519 | 45.663 | 730 | +76.98 | 1:17:43.3 |
| 49 | Argentina | 49 | 279.00 | 218.75 | 174.078 | 161.976 | 2591 | +104.92 | 1:19:28.2 |
| 50 | Atlantic Accelerator | 50 | 182.00 | 127.50 | 70.394 | 55.537 | 888 | +111.61 | 1:21:19.8 |

## Verification

- The movie was replayed headless on the packaged core (its `core.wbx`, driven by the core's own test harness) from
  power-on: Chimera's `chimera-run` and that replay agree on all three memory domains (Game State, Level and the whole
  64 MB arena) at frame 1,000 and at every 4,000 frames to 52,000. The encode's picture and sound are that replay's;
  its last picture is the main menu after the game-won sequence.
- Record: PercyPrune's video "New record !!! 2:15:04" of 2026-05-03.
