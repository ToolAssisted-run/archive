All 14 stages, using the Stage 7 and Stage 9 crusher warps, no life lost, in **62,866 input frames (17:26.04)**, timed from power-on to the last input. That last input picks the winning card in Stage 14's pizza contest; the ending plays by itself (mode `0x0D` starts on frame 64,157).

Category: fastest completion ("Complete the game as fast as possible."). This run is **not pacifist**: it defeats 86 main-stage enemies (76 with the yo-yo, 10 by skateboard/invincibility contact) and lands 33 non-fatal yo-yo hits, whereas 1321M spared all main-stage enemies (0 kills, 0 hits; tagged Pacifist version on TASVideos). It belongs in **fastest completion** (Any%), not a pacifist branch.

## Comparison
TASVideos [1321M](https://tasvideos.org/1321M) by nesrocks (2009, FCEU 0.98.12): 70,156 input frames (19:29.27 at 60 fps; ending on frame 71,399 on NesHawk). This run is **7,290 input frames (−121.30 s) shorter**. Emulator timing accounts for virtually none of that margin (1321M replays in 70,156 input frames on both FCEUX and NesHawk, with +7 lag frames on NesHawk: 485 vs 478).

## Stage times

| Stage (control to next) | Frames |
|---|---:|
| Stage 1 | 6,244 |
| Stage 2 | 4,235 |
| Stage 3 | 5,630 |
| Stage 4 | 3,157 |
| Stage 5 | 5,994 |
| Stage 6 | 3,939 |
| Stage 7 | 5,118 |
| Stage 8 | 3,243 |
| Stage 9 | 4,694 |
| Stage 10 | 3,165 |
| Stage 11 | 5,508 |
| Stage 12 | 2,692 |
| Stage 13 | 5,518 |
| Stage 14 (to last input) | 3,664 |

## Where the time comes from
- **Preserved speed-cap hopping:** The game only resets the speed cap (`$00A7`) while Noid stands on the ground (`07:C944`). Jumping on the exact landing frame keeps the higher `56/32` px/f cap (vs normal `40/32`) from Stage 3 to the end, except early in Stage 7, where the screen scrolls by itself, and for about 150 frames in Stage 13.
- **Ledge-drop 2-pixel push:** Releasing Left/Right on the first 1–2 frames after walking off a ledge shifts Noid 2 pixels forward (4 pixels on Stage 2 ice, `07:CE4B–CE67`), unused in 1321M.
- **Exhaustive pizza-contest solver & score-digit steering:** Contest decks depend on timer parity, score tens/ones digits (`$04DC/$04DD`), and stage clock (`$00E2 & 15`). Steering score digits (including via yo-yo kills) and arrival frames achieves proved-floor 2-round finishes on Stages 1, 3, 11, 13, and 14.
- **Stage 7 & 9 crushers at ROM floor:** Both crushers hit both countdown-cutting type-9 targets for the proved 2,566-frame floor (1,674 play + 892 tally/link).
- **Stage 5 board boost, Stage 3 high route, Stage 12 belts, Stage 13 climb:** Frame-3 jumps off Stage 5 boards add the board's `13/8` px/f velocity without dropping cap 56; Stage 3 holds `96/32` slope speed on the upper path; Stage 12 runs conveyor belts at `88/32`; Stage 13 chains `6A+1rel` ledge-clipping jumps into the trampoline and `top=96` auto-scroll trigger.

## Checks
Replayed from power-on in BizHawk 2.11.1 (NesHawk) to the ending (484 lag frames, 0 deaths). Left and Right, or Up and Down, are never pressed together (0 and 0). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- nesrocks, for TASVideos [1321M](https://tasvideos.org/1321M) (2009), who documented the preserved speed-cap glitch, pizza-contest card manipulation, and the Stage 7 & 9 crusher warp route.
- GuanoBowl and krieg747, for earlier Yo! Noid submissions.

The inputs were found by our own search; none are copied.
