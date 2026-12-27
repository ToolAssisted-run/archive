Another improvement thanks to better pause manipulation in level 7. A precise fall cancel allows cancelling the feather fall from much earlier, saving almost 2 seconds.

# Prince of Persia (DOS) "any%" in 11:55.67 (8576 game ticks)

- **Emulator:** Chimera, nightly 2026-12-26 (`a2b7df96`), with the SDLPoP game core, nightly 2026-12-13 (`47116fc6`, SHA-1 `DE6F43C4B7A1C50EF7E4F953FAE3B77A18EB7179`).
  Settings: `version = "1.4"`, `random_seed = 1071298164`, `fade_frames = 64`; everything else default. The game files are the user's Prince of Persia 1.4 (`PRINCE.EXE` and 21 `.DAT` files), as the project's firmware.
- **Movie:** `PrinceOfPersia-8576.chimeraProject`, 12,693 frames (steps of the game) from power-on.
- **Improves** [M100166] (eien86, Chimera SDLPoP, `11:57.500` in-game / `8598` ticks) by **22 game ticks = 1.833 s** of in-game time (and cumulatively improves [5206M] / [M4477] by **49 game ticks = 4.083 s**).
- **Goals:** any%; fastest in-game time (the game's own timer, as M100166 and 5206M); heavy luck manipulation.

## Timing

The game counts its time in ticks (719 to the game's minute; M100166's 8598 ticks leave `49:30` = `11:57.500`). This movie reaches Jaffar's death, where the game's timer stops, with `49:52` left = **8576 ticks = 11:55.667** (`11:55.67`). Chimera reports the same tick count at 12 ticks a second as `IGT 11:54.666`. From power-on through Level 14 (reunion with the Princess), the movie runs 12,693 core steps = `49,466` video frames at 60 fps (`13:44.433` real time, including cutscenes and sound-wait pauses; real time is 4.58 s longer than M100166's `13:39.85` because pausing 22 ticks earlier in Level 7 holds 300 more paused 60 fps frames while the feather-potion music finishes, at zero IGT cost).

## What we did

Building on [M100166], we ran an exhaustive full-game audit across all 13 levels (zero-pruning micro-segment BFS, unconstrained full-level beams, extreme guard manipulation sweeps, and original DOS V1.4 binary/memory checks) and found a major new **22-tick breakthrough in Level 7**:

- **Level 7 (-22 ticks vs. M100166: 485 -> 463; -34 ticks vs. 5206M including its End Delay).**
  - In [M100166], after drinking the feather potion in Room 1 and running-jumping into Room 3, the prince floated slowly (`fall_y = +4`) for 23 game ticks down to `y = 114` before pressing `Esc` on tick 380 so he would land unhurt (`HP = 2`), crouch for 3 ticks (`f109..111`), and stand upright (`f15`) at tick 394.
  - In this movie, we press `Esc` **immediately at the top of Room 3 (`y = 22`, tick 358)**, draining the feather-fall music at zero IGT cost (`1,400` paused frames) so full gravity (`fall_y: +7 -> +28`) takes over right away.
  - Falling straight into the bottom-left wall `(3,2,0)` at tick 368 (`x = 77, y = 179, f = 108`) deals 1 non-lethal HP damage (`2 -> 1`) and triggers an immediate **wall-bump crouch-cancel (`f108 -> f50`)** directly on top of gate button `(3,2,1)` — skipping both the 42-tick medium-fall stun and M100166's 3-tick soft-land crouch.
  - The prince stands upright (`f15`, `x = 82`) at tick **372** instead of **394** (**22 ticks earlier**), hits exit opener `(3,2,8)` on tick 399, climbs the stairs on tick 441, and transitions to Level 8 on tick **463** (vs. 485).
- **Single-seed luck stitching.** Rows 1–288 of Level 7 use a zero-cost alignment shift in the Room 2/7 guard drag so Level 7 finishes on seed `70561FBB`, exactly `287` RNG draws before Level 8's planned seed `1D0DC878`. Under 500-cycle DOS cutscene timing (`fade_frames = 64`), skipping the Level 8 cutscene at `287` draws lands directly on `1D0DC878`, leaving Levels 8–14 completely untouched with zero paid ticks anywhere in the run.
- **Tightness across Levels 1–13.** All other levels match M100166 tick-for-tick (including Level 1's opening pauses, Level 8's 4-no-attack guard knock, and Level 12's slide-hop sword pickup) and were verified tight by exact micro-segment BFS and full-level search.

## Level by level

Game ticks of each timed level from its first tick to its last (derived directly from official `47116fc6` core traces of both movies; Level 15 copy-protection and Level 14 Princess epilogue use 0 IGT ticks).

| Level | M100166 | This movie | Gain | Total | Notes |
|---|---:|---:|---:|---:|---|
| 1 | 234 | 234 | 0 | 0 | ties M100166 (two opening-crouch pauses; -8 vs 5206M) |
| 2 | 934 | 934 | 0 | 0 |  |
| 3 | 1100 | 1100 | 0 | 0 |  |
| 4 | 575 | 575 | 0 | 0 |  |
| 5 | 486 | 486 | 0 | 0 |  |
| 6 | 217 | 217 | 0 | 0 |  |
| 7 | 485 | 463 | 22 | 22 | early top-of-Room-3 feather-off pause + wall-bump cancel + RNG stitch |
| 8 | 737 | 737 | 0 | 22 | ties M100166 (same seed 1D0DC878 after 287 cutscene draws; -5 vs 5206M) |
| 9 | 1359 | 1359 | 0 | 22 | ties M100166 (no End Delay; -1 vs 5206M) |
| 10 | 481 | 481 | 0 | 22 |  |
| 11 | 818 | 818 | 0 | 22 |  |
| 12 | 896 | 896 | 0 | 22 | ties M100166 (faster sword pickup; -1 vs 5206M) |
| 13 | 276 | 276 | 0 | 22 | to Jaffar's death |
| **Total** | **8598** | **8576** | **22** | | `11:57.500 -> 11:55.667` (`-1.833 s`) |

*(Cumulative improvement over [5206M]'s 8625 DOS ticks: **49 ticks = 4.083 s** — L1 `-8`, L7 `-34` including End Delay, L8 `-5`, L9 `-1` End Delay, L12 `-1`.)*

## Verification

- **Chimera nightly:** `PrinceOfPersia-8576.chimeraProject` replays cleanly from power-on in Chimera `nightly-2026-12-26` (`a2b7df96`) with the official released `sdlpop` core `nightly-2026-12-13` (`47116fc6`, SHA-1 `DE6F43C4B7A1C50EF7E4F953FAE3B77A18EB7179`) without `--allow-core-mismatch`: `12,693` frames, `status=OK`, `gameTime=11:54.666` (`8576` ticks).
- **Real DOS V1.4 (DOSBox-X, 500 CPU cycles):** The exact same single-seed run (one initial seed write before Enter, pure keyboard input thereafter) replays independently on original `PRINCE.EXE` V1.4 with `8,797/8,797` key reads matched on the exact same frames, `0` kid mismatches, every level starting on its planned seed, and DOS timer `49:52` left at Jaffar's death (`8576` ticks).
- **Audio capture parity:** Because the route switches sound off (`Ctrl+S`) at Level 1 tick 120 to skip level-end fanfares, the YouTube encode uses audio from an unmuted-mixer build whose video frames, step rates, full 18-property telemetry trace, and all six core memory domain digests are byte-for-byte identical to the official `47116fc6` core.

[M100166]: https://toolassisted.run/runs/M100166/
[5206M]: https://tasvideos.org/5206M
[M4477]: https://toolassisted.run/runs/M4477/
