All fourteen fights, from Glass Joe to Mike Tyson, in **62,775 input frames (17:24.53)**, timed from power-on to the last input. That input starts the punch that wins the last fight; the ending plays by itself.

Category: fastest completion ("Complete the game as fast as possible."), ranked by real-time emulator frames (power-on to last input), **not** in-game fight time. No password is used and no fight is lost.

## Timing note
The established TASVideos publications by McHazard — [4226M](https://tasvideos.org/4226M) (12:55.73 in-game time; 63,575 frames / 17:37.84 real-time) and [6931M](https://tasvideos.org/6931M) (12:18.78 in-game time with the clock-stop glitch; 18:52.92 real-time) — optimize for the lowest sum of the 14 in-game fight clocks rather than real-time completion. This run optimizes real-time emulator frames instead, so it takes real-time-specific routes (such as the 1:00 rush one-hit KO on Piston Honda II and shorter knockdown/get-up counts on Don Flamenco II and Mr. Sandman) that are slower on the in-game clock and intentionally avoided in in-game-time TASes.

## Fight splits (real-time frames, bell to win)
The first bell rings on frame 1,041. A win falls on a grid of 16 frames, so most fights gain or lose real time in 16-frame steps.

| Fight | Frames |
|---|---:|
| Glass Joe | 2,927 |
| Von Kaiser | 2,935 |
| Piston Honda | 3,255 |
| Don Flamenco | 2,919 |
| King Hippo | 2,535 |
| Great Tiger | 3,095 |
| Bald Bull | 3,863 |
| Piston Honda II | 3,032 |
| Soda Popinski | 3,160 |
| Bald Bull II | 4,295 |
| Don Flamenco II | 3,959 |
| Mr. Sandman | 6,567 |
| Super Macho Man | 3,975 |
| Mike Tyson (to last input) | 4,055 |

## Real-time route notes
- **Piston Honda II:** when his clock shows 1:00 he rushes, and for a few frames any punch that lands knocks him out for good. This run lands a star punch there, 1,934 frames after the bell (slower on the in-game clock than a three-knockdown TKO, but faster in real time).
- **Don Flamenco II:** manipulates count-3 and count-2 get-ups (how soon he rises is drawn at the knockdown from RNG moved by player input). Because the in-game clock pauses during counts, this only saves real time.
- **Mr. Sandman:** Little Mac is never knocked down, and all three knockdowns use face punches with shorter down animations (942 frames from Sandman's second get-up to the final knockdown).

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to the ending. Opposite directions are pressed together on some frames (Left and Right on 68, Up and Down on 86). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- McHazard, for 4226M and 6931M. 4226M's times, health and star counts served as checkpoints for our search in some fights, and one, the first Piston Honda, was searched from its state at the bell.
- adelikat, Phil and Genisto, for the runs before it.

The inputs were found by our own search; none are copied.
