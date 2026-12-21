Game B, all eight events in one loop, in **16,990 input frames (4:42.70)**, timed to the last input.

## Route
Starting on High Jump and ending on Archery. With High Jump first, the last input falls in Archery and the game plays the rest out on its own. The loop ends on frame 23,978.

## Techniques
- **Event Select.** Game B's Event Select menu picks the starting event. Starting on High Jump puts Archery last, and every event is still played once.
- **Archery finish.** Five bullseyes with Round 1's first five arrows reach the qualifying grade. After that the game plays out the rest of Archery and returns to High Jump on its own, so the last 6,988 frames need no input. High Jump, last in the default order, leaves only about 1,400 hands-off frames.
- **Skeet timer.** Each round's timer counts down from 1,500, about 1.4 a frame, and runs out on round frame 1,071. Our rounds take 1,076, 1,071 and 1,071 frames, against about 1,111 each in 6679M.
- **Three attempts.** Long Jump, Javelin, Triple Jump and High Jump always take three attempts. Qualifying early doesn't end the event, so each attempt is tuned for the shortest attempt, not the longest mark.

## Comparison
- TASVideos [6679M](https://tasvideos.org/6679M) by Phil7 (2025, BizHawk 2.10): 23,541 input frames (6:31.70). This run is **6,551 input frames (−109.00 s) shorter**.
- 6679M's loop ends on frame 23,931, 47 frames before this run's. This run is shorter by input length, not a faster finish.
