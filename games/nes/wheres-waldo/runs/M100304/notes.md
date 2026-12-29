All eight stages on **Hard difficulty** in **6,816 input frames (1:53.41)**, timed from power-on to the last input. That input stops the final reel of the Launch Pad slot machine; the ending (`$0601 = 8`) starts 174 frames later, on frame 6,990, and plays out to the Moon by itself.

This improves our own [M100299](https://toolassisted.run/runs/M100299/) (7,060 frames) by **244 frames (4.06 s)**.

## What is new since M100299
| Stage | M100299 | This run | Difference |
|---|---|---|---|
| Menus, to Train Station | 307 | 47 | −260 |
| Train Station | 973 | 973 | 0 |
| Forest | 777 | 798 | +21 |
| The Cave | 472 | 469 | −3 |
| The Fairground | 1,023 | 1,022 | −1 |
| The City | 1,013 | 1,014 | +1 |
| The Subway | 992 | 992 | 0 |
| The Castle | 829 | 829 | 0 |
| Launch Pad (to last input) | 674 | 672 | −2 |
| **Total input frames** | **7,060** | **6,816** | **−244** |

- **A hidden screen that skips the copyright wait, 250 frames.** The copyright screen normally stays up for 255 frames. The game holds a button code for it: Up+Left+Select+B+A on frame 6, then Down+Right+Start+B+A on frame 7. That opens an "Extra Special Thanks" screen, and closing it with A leads straight to the title. We found the code by reading the game's program. TASVideos 2293M and M100299 both wait the screen out.
- **10 fewer frames of waiting in the menus.** The moment Train Station starts decides where Waldo hides. This run spends 10 frames beyond the shortest menus we know of, M100299 spent 20.
- **The slot machine, 2 frames.** Waiting 4 frames longer before the opening press lines the reels up better: from one reel's stop to the last input it is 204 frames instead of 216. On frame 6,745, Right and A are pressed together, so the cursor moves on in the same step in which the reel stops.
- **A slower Forest,** by 21 frames. What each stage deals out depends on everything before it, and this was the fastest whole run our search found.
- **No deliberate miss** this time: M100299 pressed A beside Waldo once, in The Fairground.

## Against TASVideos 2293M
[2293M](https://tasvideos.org/2293M) by MESHUGGAH (2013, FCEUX 2.2.0, also Hard) is 7,562 input frames (2:05.83). This run is **746 input frames (−12.41 s) shorter**.

**Emulator caveat:** 2293M desyncs on BizHawk 2.11.1 (NesHawk) in the opening scene. A scene is generated while its cutscene runs and depends on exact timing, so part of the difference in the scenes may belong to the emulator. Two stages can be compared directly:

| Stage | 2293M (FCEUX) | This run (NesHawk) | Difference |
|---|---|---|---|
| The Subway (maze) | 1,340 | 992 | 348 fewer |
| Launch Pad (slot machine, to last input) | 769 | 672 | 97 fewer |

In the maze Waldo needs two of three marks, then the exit; the third is a decoy. 2293M visits the decoy, this run doesn't.

## Checks
Category: hard (`$0600 = 2`). Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) into the ending (`$0600 = 2, $0603 = 0, $0601 = 8` on frame 6,990). Opposite directions are never pressed together: 0 frames of Left+Right, 0 of Up+Down (M100299 had 1 frame, 2293M has 4). The closing presses of four scenes hold extra buttons, which changes the random numbers of the next stage. Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- MESHUGGAH, for TASVideos 2293M (2013).

Every input from power-on was found by our own search; none are copied.
