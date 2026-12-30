All six races in **9,659 input frames (2:40.72)**, timed to the last input. The marble then rolls into the last goal by itself, 39 frames later, and the ending begins on frame 10,027.

## Comparison
[M100283](https://toolassisted.run/runs/M100283/), our run of December 27: 9,674 input frames (2:40.968). This run is **15 input frames (−0.25 s) shorter**. Its ending begins one frame later (10,027 against 10,026): the gain is in the input, not in the ending.

It is 47 input frames (−0.78 s) shorter than [M100141](https://toolassisted.run/runs/M100141/) by Arc (9,706), and 81 shorter than TASVideos [4349M](https://tasvideos.org/4349M) by Aglar and LeKukie (9,740).

Frames from the first moment of control to the goal:

| Race | M100141 | M100283 | This run | The next race starts, against M100283 |
|---|---|---|---|---|
| Practice | 362 | 368 | 368 | same frame |
| Beginner | 1,166 | 1,164 | 1,157 | 15 frames sooner |
| Intermediate | 868 | 868 | 868 | 15 sooner |
| Aerial | 1,232 | 1,221 | 1,221 | 15 sooner |
| Silly | 1,060 | 1,043 | 1,043 | 15 sooner |
| Ultimate, to the last input | 1,306 | 1,306 | 1,306 | |

## Where the 15 frames come from
- **Beginner Race:** the marble is 7 frames sooner at the goal. A race ends on a clock that ticks every 16 frames, and 7 frames are enough for the tick before.
- **The load after it** takes one of those 16 frames back, so the Intermediate Race starts 15 frames sooner.
- **The other races** take exactly as long as in M100283. As there, one pause of 44 frames in Ultimate lets the marble cross the vanishing bridges.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to the ending. No marble is lost. Left and Right, or Up and Down, are never pressed together. The encode was drawn by our own emulator from the same movie and checked against BizHawk.

## Thanks
- Aglar and LeKukie, for 4349M. Comparing times with it showed us faster ways in Beginner and in Silly, and the pause in Ultimate.
- Arc, for M100141.

The inputs were found by our own search; none are copied from either run.
