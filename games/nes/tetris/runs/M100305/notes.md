Clears Mode B at level 19, height 5, and leaves the board completely empty. The input ends after **1,975 frames (32.86 s)**, and the last seven pieces fall with nobody touching the controller. Timed from power-on to the last input.

This improves our own [M100248](https://toolassisted.run/runs/M100248/) (1,988 frames) by **13 input frames (0.22 s)**.

The board empties on frame 2,451. **That is 36 frames later than in M100248 and 61 later than in 4210M**, so this run is shorter by input, not by when the board clears.

## What is new since M100248
| | M100248 | This run |
|---|---|---|
| Input frames | 1,988 | 1,975 |
| Level starts on frame | 312 | 311 |
| Pauses (frames paused) | 3 (19) | 16 (37) |
| Lines cleared before the last input | 16 in 9 clears | 15 in 9 clears |
| Rows still standing at the last input | 9 | 10 |
| Pieces that then fall untouched | 6 | 7 |
| Board empty on frame | 2,415 | 2,451 |
| Score | 46,400 | 26,400 |

- **One more piece falls by itself.** Seven pieces, not six, drop straight down from where they appear and clear the last 10 lines. That takes 476 frames (7.92 s) without input.
- **Many short pauses.** The random number keeps ticking while the game is paused, so a pause changes which pieces come next. This run pauses 16 times, mostly for 2 frames.
- **The same starting board as M100248,** dealt from a different random number: 58 blocks of garbage, emptied with 48 pieces.

## Against TASVideos
- [4210M](https://tasvideos.org/4210M) by Archanfel & Baxter: 2,216 input frames (2,217 on TASVideos, with its unused opening reset). This run is **241 input frames (4.01 s) shorter**.
- Submission #10790 by ThorWeb, Archanfel & Baxter: 2,210 input frames. This run is **235 input frames (3.91 s) shorter**.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk): on frame 2,451 no lines are left and all 200 cells of the board are empty. No left+right or up+down presses. Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
Archanfel, Baxter and ThorWeb, whose runs this one is measured against. The input here comes from our own search.
