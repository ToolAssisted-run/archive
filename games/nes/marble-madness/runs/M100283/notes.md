All six races in **9,674 input frames (2:40.97)**, timed to the last input. The marble then rolls into the last goal by itself, 25 frames later, and the ending begins on frame 10,026.

## Comparison
[M100141](https://toolassisted.run/runs/M100141/) by Arc: 9,706 input frames (2:41.501). This run is **32 input frames (−0.53 s) shorter**, and its ending begins 32 frames sooner (10,026 against 10,058).

M100141 was made in FCEUX and this run in BizHawk, but the frame counts compare one to one: in both, the Practice Race starts on frame 435 with the same value on the game's own frame clock. TASVideos [4349M](https://tasvideos.org/4349M) by Aglar and LeKukie is 9,740 input frames, 66 more than this run.

Frames from the first moment of control to the goal:

| Race | M100141 | This run | The next race starts |
|---|---|---|---|
| Practice | 362 | 368 | same frame |
| Beginner | 1,166 | 1,164 | same frame |
| Intermediate | 868 | 868 | same frame |
| Aerial | 1,232 | 1,221 | 16 frames sooner |
| Silly | 1,060 | 1,043 | 16 more, 32 in all |
| Ultimate, to the last input | 1,306 | 1,306 | |

A race ends on a clock that ticks every 16 frames, so time is won 16 frames at a time, except in the last race. That is why 6 frames more in Practice cost nothing.

## Where the 32 frames come from
- **Aerial Race:** the marble is 9 frames ahead at the catapult and 11 ahead at the goal. That is the last frame that still makes the earlier tick.
- **Silly Race:** the gain builds up in the middle of the course. The marble is about 5 frames ahead 500 frames in, about 15 ahead at 680, and 17 ahead at the goal, one more tick.
- **Ultimate Race** is a tie: the last input comes 1,306 frames after control in both runs. As in M100141 and 4349M, one pause of 44 frames lets the marble cross the vanishing bridges.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to the ending. No marble is lost. Left and Right, or Up and Down, are never pressed together. The encode was drawn by our own emulator from the same movie and checked against BizHawk.

## Thanks
- Aglar and LeKukie, for 4349M. Comparing times with it showed us two faster ways, in Beginner and in Silly, and the pause in Ultimate.
- Arc, for M100141, the run to beat.

The inputs were found by our own search; none are copied from either run.
