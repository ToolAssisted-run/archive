A 1-0 win in **25,387 input frames (7:02.42)**, timed to the last input. The last input ends the top of the ninth, and the bottom of the ninth plays out with no input.

**This is the shortest input, not the earliest finish.** Game Set comes on frame 48,110, about five minutes later than in 4258M.

## Route
The score stays 0-0 for eight and a half innings. All 24 of our batters go out on a ball in play. In the bottom of the ninth the game ends as soon as the home team leads, so one run is enough.

## Techniques
- **Not scoring early.** A runner on first adds 60 frames before every pitch, and an inning with a run still needs three outs. Our bottom of the second takes 1,562 frames, against 3,194 in 4258M.
- **No shake-offs.** Before each pitch the game can make the pitcher shake off the catcher, which costs 75 frames. The run avoids this on all but 2 of its 51 outs.
- **Setting up the computer's pitches.** The random number generator moves once per frame while our pitcher waits, but there is no free wait when we bat. Holding the ball before the throw to first sets up the next pitch.
- **Hands-off ninth.** We played the bottom of the ninth with no input from 32,767 random states, and 619 of them win. The last throw lands on one of those. The inning takes 28 pitches: three walks, two strikeouts, then ball four with the bases loaded.

## Comparison
TASVideos [4258M](https://tasvideos.org/4258M) (2020) by tormented is 29,512 input frames, with Game Set on frame 30,147. This run is **4,125 input frames (−68.64 s) shorter**, and every half-inning through the top of the ninth is faster.

## Thanks
tormented, for 4258M.
