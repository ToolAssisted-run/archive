All 31 played stages across all five planets on the USA version, without the Japan-only pause-during-death stage-skip glitch, no deaths, in **59,596 input frames (16:31.63)**, timed from power-on to the last input. The final boss defeat sequence triggers `$002B=0xFE` on frame 60,154.

Category: no warp glitch ("Complete all stages without using the pause-during-death stage-skip glitch (USA version). Timing starts from power-on and ends at the last input."). This matches TASVideos's `baseline` branch ([369M](https://tasvideos.org/369M)), distinct from the faster Japan-only `warp glitch` branch ([3685M](https://tasvideos.org/3685M), 24,654 frames).

## Comparison
TASVideos [369M](https://tasvideos.org/369M) by nesrocks (2005, FCEU 0.98.12): 63,599 input frames (17:39.98 at 60 fps; `$002B=0xFE` ending trigger on frame 64,174 in FCEUX 2.6.6).
- **Input frames:** **4,003 fewer** (−66.61 s) than 369M's 63,599.
- **Ending trigger (`$002B=0xFE`):** **4,020 fewer** (−66.89 s) than 369M's 64,174.
- **Lag vs. non-lag breakdown:** 369M takes 64,174 frames to `$002B=0xFE` with 2,496 lag frames (61,678 non-lag) in FCEUX. This run takes 60,154 frames with 1,085 lag frames (59,069 non-lag) in BizHawk 2.11.1 (NesHawk): **2,609 fewer non-lag gameplay frames** and **1,411 fewer lag frames**.

| Section (prev clear → clear) | 369M | This run | Diff | Cumulative |
|---|---:|---:|---:|---:|
| Planet 1 · Area 1 | 2,715 | 2,468 | −247 | −247 |
| Planet 1 · Area 2 | 1,116 | 970 | −146 | −393 |
| Planet 1 · Portal 1 | 421 | 420 | −1 | −394 |
| Planet 1 · Area 3 | 7,754 | 7,511 | −243 | −637 |
| Planet 1 · Portal 2 | 1,163 | 1,177 | +14 | −623 |
| Planet 1 · Area 4 (Boss) | 1,148 | 1,137 | −11 | −634 |
| Planet 2 · Area 1 | 1,824 | 1,751 | −73 | −707 |
| Planet 2 · Portal 1 | 421 | 419 | −2 | −709 |
| Planet 2 · Area 2 | 6,347 | 6,364 | +17 | −692 |
| Planet 2 · Portal 2 | 434 | 433 | −1 | −693 |
| Planet 2 · Area 3 | 1,709 | 1,526 | −183 | −876 |
| Planet 2 · Portal 3 | 1,155 | 1,096 | −59 | −935 |
| Planet 2 · Area 4 (Boss) | 1,148 | 1,218 | +70 | −865 |
| Planet 3 · Area 1 | 3,254 | 2,602 | −652 | −1,517 |
| Planet 3 · Portal 1 | 436 | 448 | +12 | −1,505 |
| Planet 3 · Area 2 | 2,284 | 2,122 | −162 | −1,667 |
| Planet 3 · Portal 2 | 433 | 436 | +3 | −1,664 |
| Planet 3 · Area 1 (Return) | 1,038 | 960 | −78 | −1,742 |
| Planet 3 · Portal 3 | 1,056 | 1,037 | −19 | −1,761 |
| Planet 3 · Area 3 | 2,853 | 2,620 | −233 | −1,994 |
| Planet 3 · Area 4 (Boss) | 1,039 | 985 | −54 | −2,048 |
| Planet 4 · Area 1 | 1,969 | 1,719 | −250 | −2,298 |
| Planet 4 · Portal 1 | 672 | 604 | −68 | −2,366 |
| Planet 4 · Area 2 | 7,819 | 7,578 | −241 | −2,607 |
| Planet 4 · Portal 2 | 525 | 520 | −5 | −2,612 |
| Planet 4 · Area 3 (Boss) | 1,217 | 1,058 | −159 | −2,771 |
| Planet 5 · Area 1 | 1,876 | 1,735 | −141 | −2,912 |
| Planet 5 · Portal 1 | 595 | 569 | −26 | −2,938 |
| Planet 5 · Area 2 | 4,504 | 4,370 | −134 | −3,072 |
| Planet 5 · Portal 2 | 448 | 436 | −12 | −3,084 |
| Planet 5 · Final Gauntlet & Dr. Jose | 4,801 | 3,865 | −936 | −4,020 |
| **Ending trigger (`$002B=0xFE`)** | **64,174** | **60,154** | **−4,020** | **−4,020** |
| **Last input** | **63,599** | **59,596** | **−4,003** | **−4,003** |

## Where the time comes from
- **Inter-planet cutscene Start-skips:** Complete search of Start inputs across cutscenes (`0A:9BF1`) saves ~32 frames per cutscene (96+ frames over 369M) and aligns `$00A5` to the 4-/8-frame fade grid (`0E:D22F`/`D2A5`).
- **Skipping unneeded weapon power-ups:** Weapon power (`$00B2`) increases projectile lifetime only, never damage (`0F:E61C`), while every even level reached freezes gameplay for 63 frames (`0F:EAD0`). This run takes 3 of those freezes and beats the final boss at power 5 of 10.
- **2-damage combos & 4-frame option-drone cycling:** Directional combos, air attacks, and Item 32 (`$B4`, picked up without stopping in Entry 8) deal 2 damage vs 1 for neutral jabs. Turning every 2 frames sweeps Item 32 off and back onto bosses (`0E:D594`) for 2 damage every 4 frames.
- **Moving through walls:** In the air, facing left with no direction held, the wall check (`0C:8A9A`) takes a tile on Ken's left for a wall he ran into and pushes him right, 8 pixels a frame, through solid blocks. This run does it on 192 frames, mostly in Planet 1 Area 3, Planet 5 Area 2 and the final gauntlet.
- **Portal 12-frame exit grid:** Entering each open portal `4 + 12k` frames after it opens completes the warp-out in 63 frames instead of 120 (`0F:EB67`/`0C:886A`).
- **Lag reduction & subpixel RNG steering:** Avoiding unnecessary enemy spawns and projectiles cuts 1,411 lag frames vs 369M, while Ken's X subpixel (`$04A0`) steers global RNG (`$00B0`, `0E:C34F`) for faster boss patterns.

## Checks
Replayed from power-on in BizHawk 2.11.1 (NesHawk) through all 31 played stages to the ending (1,085 lag frames, 0 deaths, 0 non-portal stage skips). Left and Right, or Up and Down, are never pressed together (0 and 0). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- nesrocks, for TASVideos [369M](https://tasvideos.org/369M) (2005), the 12-frame portal trick, and baseline route.
- Cheez, for TASVideos [107M](https://tasvideos.org/107M) (2004).
- MESHUGGAH & Challenger, for TASVideos [3685M](https://tasvideos.org/3685M) (2018, Japan-only warp glitch branch).

The inputs were found by our own search; none are copied.
