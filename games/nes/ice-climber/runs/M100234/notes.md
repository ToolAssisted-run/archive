One player, all 32 mountains and all 32 condors, no deaths, in **64,935 input frames (18:00.47)**, timed to the last input. The last condor is caught on frame 64,962.

## Techniques
- **The 11-frame rule.** After each mountain, the score screen only moves on once every 11 frames. A slightly faster climb often saves nothing, so spare frames can go to steering what comes next.
- **Steered bricks.** The game keeps stepping its random numbers in its spare time. A button press uses up a little of that time, so presses on the score screen choose the next mountain's bricks.
- **Leftover fractions.** Conveyor belts and clouds move by fractions of a pixel, and the remainder carries into later mountains. A saved climb only works again if the remainders it depends on match.
- **Planning the whole run.** Our solvers saved thousands of climbs and bonus stages. A planner picked one for each mountain so that each leaves what the next one needs, and the run was then built from power-on with real presses.

## Comparison
- [M100221](https://toolassisted.run/runs/M100221/) by eien86: 65,457 input frames (18:09.156). This run is **522 input frames (−8.69 s) shorter**. By mountain, 24 are faster, 7 are tied and 1 is slower (Mountain 16, by 11 frames).
- [10883S](https://tasvideos.org/10883S) by Noxxa: 65,650 input frames. This run is 715 shorter.

## Thanks
- eien86: replaying M100221 to check our tools exposed a mistake in how we scored the bonus stage after some climbs, including Mountain 18. None of its input is used here; our own search found the climbs once the scoring was fixed.
- Noxxa, whose run beat our earlier 65,869-frame run first.
