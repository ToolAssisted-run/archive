All fourteen fights, from Glass Joe to Mike Tyson, in **62,775 input frames (17:24.53)**, timed from power-on to the last input. That input starts the punch that wins the last fight; the ending plays by itself.

Category: fastest completion ("Complete the game as fast as possible."), ranked by real-time emulator frames (power-on to last input), **not** in-game fight time. No password is used and no fight is lost.

## Comparison
TASVideos [4226M](https://tasvideos.org/4226M) (12:55.73 in-game time; 63,575 input frames / 17:37.84 real-time) and [6931M](https://tasvideos.org/6931M) (12:18.78 in-game time with the clock-stop glitch; 18:52.92 real-time) by McHazard both optimize for the lowest sum of the 14 in-game fight clocks rather than real-time frame count. This run optimizes real-time completion and is **800 input frames (−13.31 s) shorter in real time** than 4226M, using real-time-only shortcuts (such as the 1:00 KO on Piston Honda II and shorter knockdown/get-up animations) that are slower on the in-game clock and were intentionally avoided in in-game-time TASes. Both start from power-on in BizHawk (NesHawk) on the same game data, PRG1, and the first bell rings on frame 1,041 in both.

Frames from the bell to the win:

| Fight | 4226M | This run | |
|---|---|---|---|
| Glass Joe | 2,927 | 2,927 | same |
| Von Kaiser | 2,935 | 2,935 | same |
| Piston Honda | 3,255 | 3,255 | same |
| Don Flamenco | 2,919 | 2,919 | same |
| King Hippo | 2,535 | 2,535 | same |
| Great Tiger | 3,095 | 3,095 | same |
| Bald Bull | 3,863 | 3,863 | same |
| Piston Honda II | 3,351 | 3,032 | 319 fewer |
| Soda Popinski | 3,159 | 3,160 | 1 more |
| Bald Bull II | 4,295 | 4,295 | same |
| Don Flamenco II | 4,231 | 3,959 | 272 fewer |
| Mr. Sandman | 6,775 | 6,567 | 208 fewer |
| Super Macho Man | 3,975 | 3,975 | same |
| Mike Tyson, to the last input | 4,055 | 4,055 | same |

A win falls on a grid of 16 frames, so most fights gain or lose time 16 frames at a time. Between the fights both movies take the same time, except one frame fewer here after Piston Honda II and one after Soda Popinski.

## Where the time comes from (real-time differences vs. 4226M)
- **Piston Honda II, 319 frames:** when his clock shows 1:00 he rushes, and for a few frames any punch that lands knocks him out for good. This run lands a star punch there, 1,934 frames after the bell; 4226M takes a faster-IGT three-knockdown TKO (slower in real time, faster on the in-game clock).
- **Don Flamenco II, 272 frames:** he gets up at the count of 3 and then 2, not 8 both times. How soon he rises is drawn at the knockdown, from a random number that the player's input moves; because the in-game clock pauses during counts, this only saves real time.
- **Mr. Sandman, 208 frames:** Little Mac is never knocked down here; in 4226M he is, once, before the last knockdown. From Sandman's second get-up to that knockdown this run takes 942 frames, 4226M 1,070. Every knockdown here comes from a right to the face, and he lies longer after the body blows of 4226M's second and third knockdowns: 34 and 41 frames.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to the ending. Opposite directions are pressed together on some frames (Left and Right on 68, Up and Down on 86), as in 4226M (1 and 8). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- McHazard, for 4226M and 6931M. 4226M's times, health and star counts served as checkpoints for our search in some fights, and one, the first Piston Honda, was searched from its state at the bell.
- adelikat, Phil and Genisto, for the runs before it.

The inputs were found by our own search; none are copied.
