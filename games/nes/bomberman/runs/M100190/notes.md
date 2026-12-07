A few months ago I tried making a TAS for bomberman using jaffarPlus. It did succeed, but it was easy to find manual improvements. Then, after some research we even found Takanawa-san's movie, which was a hidden gem -- an incredibly optimized movie from a relatively unknown TASer. Now, with the help of AI and jaffarPlus, I was able to finally beat him.  

# Bomberman (NES) "any%" in 21:10.424 (76,351 frames)

- **Emulator:** quickerNES, in Chimera (nightly f269f7f6, core package chimera-core-quickernes 143c59f9), one standard
  controller. ROM: Bomberman (USA), SHA1 `12531701E633D2196C9A15F944B101A8205248E4`.
- **Movie:** `bomberman-76351.chimeraProject`, 76,351 frames from power-on to the last input (the frame Bomberman enters
  the stage 50 exit).
- **Against:** Takanawa's TAS ([YouTube 3EjTKqNN8p8], FCEUX, 2023), 76,466 frames (21:12.338) by its on-screen frame
  counter: **115 frames (1.914 s) faster**. Their timing is read from the video's overlay, so it may be off by a frame.
  The previous submission of this game ([#10639], 106,933 frames, cancelled) is 30,582 frames slower.
- **Goals:** fastest completion; heavy luck manipulation; no explosion lag unless the explosion kills an enemy or
  breaks a wall; in the bonus stages every explosion kills, and as many kills as the stage's fixed length allows.

## What we did

- **The engine first.** The game was decompiled completely, every routine and RAM address understood, and rewritten as
  an exact C++ engine. It was checked against quickerNES at every CPU instruction over three million frames, and runs
  about ten times faster. Every stage was then searched with JaffarPlus on that engine, guided by an estimate of the
  frames a position still needs: the walks to every task, and the bombs already ticking played out to see what they
  will hit.
- **Stage layouts are luck.** A stage's board (bricks, exit, enemies) is drawn from the random generator, whose state
  at the previous stage's end is in effect the number of draws made so far; enemies draw when they turn and when they
  respawn. So each stage's last frames were searched again, pulled toward other draw counts, and the candidate
  endings were ranked by short searches of the stage they lead to. Boards differ by hundreds of frames.
- **The starting phase.** Enemy speed, input and flames all follow a frame counter; entering a stage 1 to 3 frames
  later changes how it plays (up to 80 frames on one board). Each stage was searched from all four phases.
- **The stage card race.** The wait before a stage card polls the vblank flag against the NMI; buttons held during
  the clear tune lengthen the NMI by two cycles each and decide the race. Every transition takes the minimum 5 frames
  (an unmanipulated one takes up to 16).
- **Bonus stages.** They end on a fixed 64-frame grid, so the stage before each is polished to cross a grid point
  where it can; inside them the kills cost nothing. Bonus 10 was re-rolled for a stage-50 board with every enemy in
  the left half and the exit beside the rightmost one: stage 50 then takes 427 frames of play.
- **Movement.** Pressing A with no free bomb slot drops nothing but pulls Bomberman toward his cell's centre: the
  first half of every cell goes at double speed. The detonator, wallpass, bombpass and flamepass do the rest; the
  mystery items of stages 26 and 34 (invincibility) are taken, the other items after stage 11 only where they pay.

## Level by level

A level ends on its clear (the same definition for both movies: 195 frames before the screen goes dark), level 50 on
the last input. A level's length runs from the previous level's end, so the levels after a bonus stage include it.
Gain is their length less ours. (The comparison video syncs at the start of each level's play instead, so its
per-level numbers differ; its total is the same.)

| Level | Takanawa end | Our end | Takanawa length | Our length | Gain | Total | Notes |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 1892 | 1157 | 1893 | 1158 | +735 | +735 |  |
| 2 | 3791 | 2593 | 1899 | 1436 | +463 | +1198 |  |
| 3 | 5445 | 4757 | 1654 | 2164 | -510 | +688 |  |
| 4 | 6828 | 5921 | 1383 | 1164 | +219 | +907 |  |
| 5 | 8129 | 7216 | 1301 | 1295 | +6 | +913 |  |
| 6 | 11483 | 10520 | 3354 | 3304 | +50 | +963 | with the bonus stage before it |
| 7 | 12625 | 11593 | 1142 | 1073 | +69 | +1032 |  |
| 8 | 13766 | 12836 | 1141 | 1243 | -102 | +930 |  |
| 9 | 15025 | 14089 | 1259 | 1253 | +6 | +936 |  |
| 10 | 16341 | 15417 | 1316 | 1328 | -12 | +924 |  |
| 11 | 19555 | 18759 | 3214 | 3342 | -128 | +796 | with the bonus stage before it |
| 12 | 20533 | 19688 | 978 | 929 | +49 | +845 |  |
| 13 | 21498 | 20902 | 965 | 1214 | -249 | +596 |  |
| 14 | 22565 | 21996 | 1067 | 1094 | -27 | +569 |  |
| 15 | 23605 | 23087 | 1040 | 1091 | -51 | +518 |  |
| 16 | 26754 | 26407 | 3149 | 3320 | -171 | +347 | with the bonus stage before it |
| 17 | 27846 | 27437 | 1092 | 1030 | +62 | +409 |  |
| 18 | 28839 | 28344 | 993 | 907 | +86 | +495 |  |
| 19 | 29959 | 29471 | 1120 | 1127 | -7 | +488 |  |
| 20 | 30809 | 30357 | 850 | 886 | -36 | +452 |  |
| 21 | 34053 | 33696 | 3244 | 3339 | -95 | +357 | with the bonus stage before it |
| 22 | 35224 | 34835 | 1171 | 1139 | +32 | +389 |  |
| 23 | 36218 | 35835 | 994 | 1000 | -6 | +383 |  |
| 24 | 37330 | 36884 | 1112 | 1049 | +63 | +446 |  |
| 25 | 38292 | 37802 | 962 | 918 | +44 | +490 |  |
| 26 | 41476 | 40994 | 3184 | 3192 | -8 | +482 | with the bonus stage before it |
| 27 | 42498 | 41737 | 1022 | 743 | +279 | +761 |  |
| 28 | 43532 | 42707 | 1034 | 970 | +64 | +825 |  |
| 29 | 44381 | 43528 | 849 | 821 | +28 | +853 |  |
| 30 | 45451 | 44557 | 1070 | 1029 | +41 | +894 |  |
| 31 | 48888 | 47930 | 3437 | 3373 | +64 | +958 | with the bonus stage before it |
| 32 | 49839 | 48865 | 951 | 935 | +16 | +974 |  |
| 33 | 50816 | 49856 | 977 | 991 | -14 | +960 |  |
| 34 | 51886 | 50850 | 1070 | 994 | +76 | +1036 |  |
| 35 | 52850 | 51838 | 964 | 988 | -24 | +1012 |  |
| 36 | 56000 | 55137 | 3150 | 3299 | -149 | +863 | with the bonus stage before it |
| 37 | 57061 | 56193 | 1061 | 1056 | +5 | +868 |  |
| 38 | 58138 | 57197 | 1077 | 1004 | +73 | +941 |  |
| 39 | 59100 | 58092 | 962 | 895 | +67 | +1008 |  |
| 40 | 62446 | 61395 | 3346 | 3303 | +43 | +1051 | with the bonus stage before it |
| 41 | 63519 | 62440 | 1073 | 1045 | +28 | +1079 |  |
| 42 | 64486 | 63477 | 967 | 1037 | -70 | +1009 |  |
| 43 | 65425 | 64743 | 939 | 1266 | -327 | +682 |  |
| 44 | 66381 | 65634 | 956 | 891 | +65 | +747 |  |
| 45 | 69683 | 68925 | 3302 | 3291 | +11 | +758 | with the bonus stage before it |
| 46 | 70670 | 69902 | 987 | 977 | +10 | +768 |  |
| 47 | 71645 | 71195 | 975 | 1293 | -318 | +450 |  |
| 48 | 72701 | 72251 | 1056 | 1056 | +0 | +450 |  |
| 49 | 73511 | 73298 | 810 | 1047 | -237 | +213 |  |
| 50 | 76465 | 76350 | 2954 | 3052 | -98 | +115 | with the bonus stage before it; to the last input |

Total: +115 frames (their movie 76466 frames, ours 76351)

## Verification

The movie replays on quickerNES with the RAM identical to our engine's on every frame. It plays in Chimera's nightly
f269f7f6 with the pinned quickerNES package; the RAM after its last frame equals quickerNES's. quickerNES does not
model the DMC's pad-read conflict, so the movie is not expected to sync on NesHawk or a console.

[YouTube 3EjTKqNN8p8]: https://www.youtube.com/watch?v=3EjTKqNN8p8
[#10639]: https://tasvideos.org/10639S
