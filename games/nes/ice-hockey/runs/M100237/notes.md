Sweden beats the computer's USA 1–0 in regulation. The input ends after **1,137 frames (18.92 s)**, at the faceoff after the goal, and nobody touches the controller for the rest of the game. Timed to the last input.

With no input, the game plays out to its final horn on frame 29,204. **That is 464 frames (7.72 s) later than 5082M's**, so this run is shorter by input, not by when the game ends.

## Techniques
- **One early goal.** Sweden wins the opening faceoff and scores about a second and a half later. One goal is enough, and each extra one would stop the clock for a celebration.
- **Frozen faceoff.** Matching the computer's A taps locks the faceoff while the clock keeps running. Tying the one after the goal drains the rest of period 1.
- **No random numbers.** The computer's choices come from a counter that ticks every frame. Small changes in period 1 decide what it does in periods 2 and 3.
- **The crease trap.** In both later periods a stray shot stops inside a goal crease. All four computer skaters push against the crease line, just out of reach of the puck, until the buzzer.
- **Search.** We compiled the game to native code and searched for a period 1 whose later periods hold the lead with no input. The result was then checked from power-on in BizHawk 2.11.1 (NesHawk).

## Comparison
- [5082M](https://tasvideos.org/5082M) by ShesChardcore: 20,261 input frames. This run is **19,124 input frames (−5:18.21) shorter**.

## Thanks
- ShesChardcore, whose run froze the faceoffs in periods 1 and 3. Our early versions followed that plan. The input here comes from our own search.
