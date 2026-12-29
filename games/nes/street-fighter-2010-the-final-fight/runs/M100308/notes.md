All 31 played stages across all five planets on the USA version, without the Japan-only pause-during-death stage-skip glitch, no deaths, in **60,917 input frames (16:53.61)**, timed from power-on to the last input. The final boss defeat sequence triggers `$002B=0xFE` on frame 61,473.

Category: no warp glitch ("Complete all stages without using the pause-during-death stage-skip glitch (USA version). Timing starts from power-on and ends at the last input."). This matches TASVideos's `baseline` branch ([369M](https://tasvideos.org/369M)), distinct from the faster Japan-only `warp glitch` branch ([3685M](https://tasvideos.org/3685M), 24,654 frames).

## Comparison
TASVideos [369M](https://tasvideos.org/369M) by nesrocks (2005, FCEU 0.98.12): 63,599 input frames (17:39.98 at 60 fps; `$002B=0xFE` ending trigger on frame 64,174 in FCEUX 2.6.6 and 64,178 when resynced on MesenCE 2.2.1).
- **Input frames:** **2,682 fewer** (−44.63 s) than 369M's 63,599.
- **Ending trigger (`$002B=0xFE`):** **2,701 fewer** (−44.94 s) than 369M's 64,174.
- **Lag vs. non-lag breakdown:** 369M takes 64,174 frames to `$002B=0xFE` with 2,496 lag frames (61,678 non-lag) in FCEUX (2,501 lag in MesenCE resync, +5 lag / +4 total from emulator differences). This run takes 61,473 frames with 1,302 lag frames (60,171 non-lag): **1,507 fewer non-lag gameplay frames** and **1,194 fewer lag frames**.

| Planet | Control | Clear | Duration |
|---|---:|---:|---:|
| Planet 1 (Entries 0–5) | 864 | 14,039 | 13,175 |
| Planet 2 (Entries 6–12) | 14,893 | 26,933 | 12,040 |
| Planet 3 (Entries 13–20) | 27,761 | 38,283 | 10,522 |
| Planet 4 (Entries 21–25) | 39,131 | 49,941 | 10,810 |
| Planet 5 (Entries 27–31, to `$2B=FE`) | 50,789 | 61,473 | 10,684 |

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
