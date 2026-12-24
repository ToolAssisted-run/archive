All 21 levels (0 to 20) in **20,124 input frames (5:34.85)**, timed to the last input.

## Credit
This run builds on TASVideos [4058M](https://tasvideos.org/4058M) (2019) by poco_cpp, inari80000 and tas_suki, who are credited as co-authors.
- 108 of this run's 217 pills land in the same place and orientation, in the same order, as in 4058M.
- Levels 0, 3, 7, 8 and 10 use the same placements throughout. The Level 3 search was seeded with 4058M's plan.
- Levels 1, 2, 6, 11 and 15 match for more than half of their pills.
- Levels 5, 9, 16, 17, 18 and 20 are played on different boards from 4058M's.

## Route
Like 4058M, the run resets after each level. Reset keeps the level counter but restarts the random number generator, so every level starts from a known state.

## Techniques
- **Choosing the board.** The options menu steps the random number generator once per frame. Waiting there picks the level's viruses and pills.
- **Bottle wipe.** From Level 3 on, a large chain can make the scoring routine run past the end of the frame. The NMI then interrupts it, and player 2's input on that frame steers a wipe that clears the bottle. 4058M uses the same glitch.
- **Paying for a better board.** Level 5 waits 58 frames longer than 4058M and clears 141 frames sooner. Level 16 waits 118 frames and needs three fewer pills. Level 17 waits 3 frames longer and clears 141 frames sooner.
- **Music.** Music is switched off from Level 7, which saves a few frames. Sound effects stay on.

## Comparison
4058M is 20,614 input frames. This run is **490 input frames (−8.15 s) shorter**, and no level is slower. The largest gains are Level 17 (138 frames), Level 19 (99), Level 5 (83) and Level 18 (78).
