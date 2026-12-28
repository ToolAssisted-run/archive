Game B, one loop of all three stages, no life lost, in **10,331 input frames (2:51.90)**, timed to the last input. After it Popeye stands still, and the last 15 letters of Stage 3 fall onto him. The stage clears by itself on frame 12,800.

## Comparison
[M100278](https://toolassisted.run/runs/M100278/), our run of December 27: 10,340 input frames (2:52.050). This run is **9 input frames (−0.15 s) shorter**. It is 518 input frames (−8.62 s) shorter than [M100270](https://toolassisted.run/runs/M100270/) (10,849, earlier on December 27) and 2,091 input frames (−34.79 s) shorter than [M100239](https://toolassisted.run/runs/M100239/) (12,422, November 30).

| Stage | M100239 | M100270 | M100278 | This run |
|---|---|---|---|---|
| 1, cleared | 4,543 | 4,543 | 4,543 | 4,543 |
| 2, cleared | 7,639 | 7,610 | 7,610 | 7,610 |
| 3, last input | 12,422 | 10,849 | 10,340 | 10,331 |
| 3, cleared | 12,510 | 12,800 | 12,800 | 12,800 |

The gain is in the input, not in the clear: no stage clears sooner than in M100278. TASVideos [2251M](https://tasvideos.org/2251M) (2013) by MESHUGGAH is 12,675 input frames, 2,344 more than this run.

## What is new since M100278
- **One pixel to the left, nine frames sooner.** The two runs are the same up to frame 10,062. From there Popeye takes another route to stop one pixel to the left (`x = 143` instead of `x = 144`, same height `y = 147`) and lets go of the pad 9 frames earlier, still with 9 of Stage 3's 24 letters caught.
- **A slightly longer wait.** He stands there for 2,469 frames (41.08 s) without a press; in M100278 it was 2,460 (40.93 s).
- **Outliving Brutus.** What Brutus does depends on the game's random numbers, and those depend on the inputs. In the search that found this run, 2 of 74,569 tries at standing still lived to the clear.

The letters still come to him by the trick of M100270: one letter lies in the water from frame 9,772 to 9,922, which changes where the later ones fall.

Stage 1 and most of Stage 2 (to about frame 7,100) are taken from M100239, except for three frames in the first 13. The run never picks up the spinach.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk): all three stages clear, 3 lag frames. Left and Right, or Up and Down, are never pressed together. The encode was drawn by our own emulator from the same movie and checked against BizHawk.

## Thanks
MESHUGGAH, for 2251M. None of its input is used here.
