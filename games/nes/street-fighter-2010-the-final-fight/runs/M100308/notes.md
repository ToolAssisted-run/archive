All 31 played stages across all five planets on the USA version, without the Japan-only pause-during-death stage-skip glitch, no deaths, in **60,917 input frames (16:53.61)**, timed from power-on to the last input. The final boss defeat sequence triggers `$002B=0xFE` on frame 61,473.

Category: no warp glitch ("Complete all stages without using the pause-during-death stage-skip glitch (USA version). Timing starts from power-on and ends at the last input."). This matches TASVideos's `baseline` branch ([369M](https://tasvideos.org/369M)), distinct from the faster Japan-only `warp glitch` branch ([3685M](https://tasvideos.org/3685M), 24,654 frames).

## Comparison
TASVideos [369M](https://tasvideos.org/369M) by nesrocks (2005, FCEU 0.98.12): 63,599 input frames (17:39.98 at 60 fps; `$002B=0xFE` ending trigger on frame 64,174 in FCEUX 2.6.6).
- **Input frames:** **2,682 fewer** (−44.63 s) than 369M's 63,599.
- **Ending trigger (`$002B=0xFE`):** **2,701 fewer** (−44.94 s) than 369M's 64,174.
- **Lag vs. non-lag breakdown:** 369M takes 64,174 frames to `$002B=0xFE` with 2,496 lag frames (61,678 non-lag) in FCEUX. This run takes 61,473 frames with 1,302 lag frames (60,171 non-lag) in BizHawk 2.11.1 (NesHawk): **1,507 fewer non-lag gameplay frames** and **1,194 fewer lag frames**.

| Section (prev clear → clear) | 369M | This run | Diff | Cumulative |
|---|---:|---:|---:|---:|
| Planet 1 · Area 1 | 2,715 | 2,647 | −68 | −68 |
| Planet 1 · Area 2 | 1,116 | 1,051 | −65 | −133 |
| Planet 1 · Portal 1 | 421 | 421 | 0 | −133 |
| Planet 1 · Area 3 | 7,754 | 7,582 | −172 | −305 |
| Planet 1 · Portal 2 | 1,163 | 1,183 | +20 | −285 |
| Planet 1 · Area 4 (Boss) | 1,148 | 1,155 | +7 | −278 |
| Planet 2 · Area 1 | 1,824 | 1,784 | −40 | −318 |
| Planet 2 · Portal 1 | 421 | 421 | 0 | −318 |
| Planet 2 · Area 2 | 6,347 | 6,394 | +47 | −271 |
| Planet 2 · Portal 2 | 434 | 445 | +11 | −260 |
| Planet 2 · Area 3 | 1,709 | 1,537 | −172 | −432 |
| Planet 2 · Portal 3 | 1,155 | 1,110 | −45 | −477 |
| Planet 2 · Area 4 (Boss) | 1,148 | 1,203 | +55 | −422 |
| Planet 3 · Area 1 | 3,254 | 2,652 | −602 | −1,024 |
| Planet 3 · Portal 1 | 436 | 435 | −1 | −1,025 |
| Planet 3 · Area 2 | 2,284 | 2,198 | −86 | −1,111 |
| Planet 3 · Portal 2 | 433 | 435 | +2 | −1,109 |
| Planet 3 · Area 1 (Return) | 1,038 | 966 | −72 | −1,181 |
| Planet 3 · Portal 3 | 1,056 | 1,038 | −18 | −1,199 |
| Planet 3 · Area 3 | 2,853 | 2,618 | −235 | −1,434 |
| Planet 3 · Area 4 (Boss) | 1,039 | 1,008 | −31 | −1,465 |
| Planet 4 · Area 1 | 1,969 | 1,756 | −213 | −1,678 |
| Planet 4 · Portal 1 | 672 | 635 | −37 | −1,715 |
| Planet 4 · Area 2 | 7,819 | 7,654 | −165 | −1,880 |
| Planet 4 · Portal 2 | 525 | 543 | +18 | −1,862 |
| Planet 4 · Area 3 (Boss) | 1,217 | 1,070 | −147 | −2,009 |
| Planet 5 · Area 1 | 1,876 | 1,761 | −115 | −2,124 |
| Planet 5 · Portal 1 | 595 | 601 | +6 | −2,118 |
| Planet 5 · Area 2 | 4,504 | 4,389 | −115 | −2,233 |
| Planet 5 · Portal 2 | 448 | 436 | −12 | −2,245 |
| Planet 5 · Final Gauntlet & Dr. Jose | 4,801 | 4,345 | −456 | −2,701 |
| **Ending trigger (`$002B=0xFE`)** | **64,174** | **61,473** | **−2,701** | **−2,701** |
| **Last input** | **63,599** | **60,917** | **−2,682** | **−2,682** |

## Where the time comes from
- **Inter-planet cutscene Start-skips:** Complete search of Start inputs across cutscenes (`0A:9BF1`) saves ~32 frames per cutscene (96+ frames over 369M) and aligns `$00A5` to the 4-/8-frame fade grid (`0E:D22F`/`D2A5`).
- **Skipping unneeded weapon power-ups:** Weapon power (`$00B2`) increases projectile lifetime only, never damage (`0F:E61C`), while every even level reached freezes gameplay for 63 frames (`0F:EAD0`). This run takes 4 of those freezes and beats the final boss at power 4 of 10.
- **2-damage combos & 4-frame option-drone cycling:** Directional combos, air attacks, and Item 32 (`$B4`, picked up without stopping in Entry 8) deal 2 damage vs 1 for neutral jabs. Turning every 2 frames sweeps Item 32 off and back onto bosses (`0E:D594`) for 2 damage every 4 frames.
- **Portal 12-frame exit grid:** Entering each open portal `4 + 12k` frames after it opens completes the warp-out in 63 frames instead of 120 (`0F:EB67`/`0C:886A`).
- **Lag reduction & subpixel RNG steering:** Avoiding unnecessary enemy spawns and projectiles cuts 1,194 lag frames vs 369M, while Ken's X subpixel (`$04A0`) steers global RNG (`$00B0`, `0E:C34F`) for faster boss patterns.

## Checks
Replayed from power-on in BizHawk 2.11.1 (NesHawk) through all 31 played stages to the ending (1,302 lag frames, 0 deaths, 0 non-portal stage skips). Left and Right, or Up and Down, are never pressed together (0 and 0). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- nesrocks, for TASVideos [369M](https://tasvideos.org/369M) (2005), the 12-frame portal trick, and baseline route.
- Cheez, for TASVideos [107M](https://tasvideos.org/107M) (2004).
- MESHUGGAH & Challenger, for TASVideos [3685M](https://tasvideos.org/3685M) (2018, Japan-only warp glitch branch).

The inputs were found by our own search; none are copied.
