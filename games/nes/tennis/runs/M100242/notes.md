Level 5, both matches won 6-0, 6-0, in **37,239 input frames (10:19.63)**, timed to the last input. The last input is in the second-to-last game, and the last game plays out with no input.

**This is the shortest input, not the earliest finish.** The second match is won on frame 42,607, against frame 40,948 for 4878M.

## Credit
This run builds on [4878M](https://tasvideos.org/4878M) (2022) by eien86, who is credited as co-author. Our first version adapted 4878M's inputs to BizHawk's NesHawk core, and later versions were searched from there, point by point. The faster returns, the air swings and the hands-off last game are new.

## Techniques
- **The 11-frame clock.** After a point, the next serve can only start on every 11th frame. Winning a point faster helps only if it reaches an earlier start.
- **Faster returns.** A point on the computer's serve takes 226 frames from the toss, against 240 to 262 in 4878M. On our own serves 4878M was already as fast.
- **Steering the random numbers.** The game keeps drawing random numbers in whatever time is left in each frame. Moving or swinging uses some of that time, so our inputs decide the computer's serves and mistakes.
- **Air swings.** Four swings at nothing, two each after points 89 and 90, change the random numbers without costing a frame.
- **Hands-off last game.** The computer serves the last game. After our last input it wins two points but double-faults four times, and so loses the game and the match on its own.

## Comparison
4878M is 40,627 input frames. This run is **3,388 input frames (−56.37 s) shorter**. 4878M was made on the QuickNES core and doesn't sync on NesHawk, so its match-win frame comes from a different core.

## Thanks
eien86, for 4878M.
