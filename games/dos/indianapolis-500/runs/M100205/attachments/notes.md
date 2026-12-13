# Indianapolis 500: The Simulation (DOS) "kill all opponents" in 1:09.00 (4,836 frames)

## The movie

- **Game**: Indianapolis 500: The Simulation (Papyrus Design Group / Electronic Arts, 1989), the DOS version on one 720 KB disk (`Disk1.ima`, sha1 `aa21e32da1c091a9302de80f1c4285fc085e353d`; `INDY.EXE` dated 1993-02-19, md5 `1d2a43fee6a009aa1707e97ad0705cd6`).
- **Emulator**: Chimera (nightly 414da0c9; the movie was made on nightly efc71ad9 and replayed from power-on on both, with the same memory at its end) with its DOSBox-X core (chimera-core-dosbox-x, DOSBox-X 2026.12.01) built from the branch `analog-joystick` (commit ee84dff on 83f4813a): it adds analog joystick axes and a Start Command setting. Settings: the default machine (1993 IBM PS/2 53 SLC2 486), joystick 1 on, joystick 2 off, Start Command `INDY.EXE /R` (the game's Roland driver), MIDI device `mt32_old` (a Roland MT-32 with the v1.07 ROMs: `MT32_CONTROL.ROM` sha1 `b083518fffb7f66b03c23b7eb4f868e62dc5a987`, `MT32_PCM.ROM` sha1 `f6b1eebc4b2d200ec6d3d21d51325d5b48c60252`), everything else at its default.
- **Category**: "kill all opponents": every one of the 32 AI cars put out of the race, the player's car still running, in the least time from power-on. The race is picked straight from the menu after the copy protection (no practice, no set-up): the 10-lap race, the only one without yellow flags (in the others the first car out brings the pace car 75 steps later and holds the field at about 90 mph). It has no car damage either, so the player's car cannot be put out. The movie ends in the frame where the 32nd car goes out of the race (the game's own flag in the car's record, +34h), with the player's car still driving.
- **Input**: joystick 1, analog (the stick steers, button 1 the throttle, button 2 the brake), and the keyboard: the menus, the protection's answer, and the down arrow (reverse) in the race.
- **Length**: 4,836 frames, 1:09.00 at Chimera's frame rates (70.0866 Hz in the boot's text mode, 70.0863 Hz in the game's mode 0Dh). The encode goes on 350 frames (5.0 s) at rest after it.
- **Movie file**: `indy500-kill-all-opponents.chimeraProject` (the inputs; the game files are not in it).
- **No earlier movie**: the first movie of this goal.
- **Goals**: kills all opponents; uses analog input (joystick); manipulates luck (the frame the race is picked, which sets the random numbers the AI cars draw).

## The race

The game's physics runs 15 steps a second of game time (a step every 4th tick of its 60 Hz timer). The race is 830 steps from its start to the last car out; the player starts 33rd, last, on the outside of the grid's last row.

1. **Steps 1-10.** The player steers left into the two cars beside it on the last row (the 32nd and 31st on the grid): both out at steps 6 and 10. Their wrecks slide on to the start of the pit wall, where the racing surface narrows to 260 units beside the pit lane, and stop there, one against each wall (1,396 ft before the line, lateral 580; 1,241 ft before the line, lateral 320).
2. **Steps 11-461.** Slowed by the two hits from the rolling start's 92 mph, the player's car coasts down to about 7 mph from step 133 and creeps along (a throttle tap every 3-4 steps: 72 taps), then speeds up and brakes to a stop 1,455 ft before the line, 85 ft before the pit wall, where it waits until step 553.
3. **Steps 554-830.** The leaders come round at full speed (about 216 mph: no yellow flag) and find the two wrecks. The player pulls out just in front of them and weaves across the narrow section, braking and swerving from lock to lock (the reverse key held for 24 steps, up to 144 mph), so that the arriving field piles into the wrecks, the player's car and each other. A car hit hard by another (a severity of A0h, about 17 mph across) goes out of the race, and its wreck stays where it stops: 30 cars out in 255 steps. The player's car is still driving at the end (20 mph).

| crash | step | frame | time from power-on | the car's place on the grid | where |
|---|---|---|---|---|---|
| 1 | 6 | 916 | 0:13.07 | 32nd | 2,038 ft before the line, lateral 463 |
| 2 | 10 | 935 | 0:13.34 | 31st | 1,996 ft before the line, lateral 385 |
| 3 | 576 | 3,628 | 0:51.76 | 2nd | 1,435 ft before the line, lateral 525 |
| 4 | 579 | 3,642 | 0:51.96 | 1st | 1,401 ft before the line, lateral 400 |
| 5 | 583 | 3,661 | 0:52.24 | 3rd | 1,373 ft before the line, lateral 412 |
| 6 | 593 | 3,709 | 0:52.92 | 5th | 1,229 ft before the line, lateral 395 |
| 7 | 615 | 3,813 | 0:54.40 | 8th | 1,147 ft before the line, lateral 494 |
| 8 | 631 | 3,889 | 0:55.49 | 4th | 1,102 ft before the line, lateral 525 |
| 9 | 635 | 3,908 | 0:55.76 | 9th | 1,106 ft before the line, lateral 451 |
| 10 | 658 | 4,018 | 0:57.33 | 7th | 715 ft before the line, lateral 526 |
| 11 | 669 | 4,070 | 0:58.07 | 6th | 625 ft before the line, lateral 476 |
| 12 | 675 | 4,099 | 0:58.49 | 12th | 608 ft before the line, lateral 505 |
| 13 | 707 | 4,251 | 1:00.65 | 10th | 364 ft before the line, lateral 527 |
| 14 | 710 | 4,265 | 1:00.85 | 21st | 1,100 ft before the line, lateral 383 |
| 15 | 718 | 4,303 | 1:01.40 | 14th | 298 ft before the line, lateral 475 |
| 16 | 721 | 4,317 | 1:01.60 | 13th | 137 ft before the line, lateral 466 |
| 17 | 739 | 4,403 | 1:02.82 | 11th | 920 ft before the line, lateral 468 |
| 18 | 742 | 4,417 | 1:03.02 | 18th | 903 ft before the line, lateral 366 |
| 19 | 764 | 4,522 | 1:04.52 | 16th | 42 ft before the line, lateral 490 |
| 20 | 772 | 4,560 | 1:05.06 | 23rd | 576 ft before the line, lateral 474 |
| 21 | 776 | 4,579 | 1:05.33 | 22nd | 186 ft past the line, lateral 379 |
| 22 | 779 | 4,593 | 1:05.53 | 19th | 634 ft before the line, lateral 481 |
| 23 | 783 | 4,612 | 1:05.80 | 20th | 801 ft before the line, lateral 506 |
| 24 | 785 | 4,622 | 1:05.95 | 17th | 179 ft past the line, lateral 401 |
| 25 | 792 | 4,655 | 1:06.42 | 26th | 183 ft past the line, lateral 533 |
| 26 | 793 | 4,660 | 1:06.49 | 15th | 199 ft past the line, lateral 458 |
| 27 | 798 | 4,684 | 1:06.83 | 27th | 385 ft before the line, lateral 515 |
| 28 | 799 | 4,688 | 1:06.89 | 29th | 661 ft before the line, lateral 379 |
| 29 | 805 | 4,717 | 1:07.30 | 24th | 554 ft before the line, lateral 526 |
| 30 | 808 | 4,731 | 1:07.50 | 25th | 193 ft before the line, lateral 451 |
| 31 | 829 | 4,831 | 1:08.93 | 28th | 496 ft before the line, lateral 526 |
| 32 | 830 | 4,836 | 1:09.00 | 30th | 512 ft before the line, lateral 453 |

(the steps from the race's start; the frame is the end of the step on Chimera, where each step was observed while the movie was made; "where" is along the front straight: the line is 2,310 ft from its start, the pit wall from 1,370 ft before it to 770 ft past it, the racing surface lateral 320-580 beside it; the grid's 1st is the pole)

## How it was made

- **The engine.** The tools are those of the 200-lap TAS: `INDY.EXE` (hand-written assembly packed with EXEPACK) was
  decompiled into a C++ engine that runs the original program exactly as DOSBox-X does (the same memory after every
  BIOS and DOS service and at every frame, the same interrupts at the same instructions; checked in 21 sessions from
  power-on against an instrumented DOSBox-X), with the game's code recompiled to C++. The car's physics and the other
  cars run inside the game's timer interrupt, apart from the rendering, so the engine runs the race's steps alone, a
  few million a second on 100-120 threads.
- **The contact rules** (the decompilation): every step each car is tested against its neighbours within 40 units
  along the track and 39 across, and the wrecks are tested the same way. The severity is the difference of the lateral
  speeds plus an eighth of the difference of the speeds. From A0h the hit is hard and puts the other car out; below it
  the speeds are only exchanged. A wreck slides with friction, bounces off the walls and stays: in the 10-lap race
  nothing clears it. The AI looks at the next three cars ahead only, within 1,000 units, and needs about 2,250 units to
  stop from racing speed: it cannot avoid a closed track.
- **The search.** The player's controls were searched as segments (a duration, a steering law and a pedal) by hill
  climbing on 112 threads, each trial scored by the cars out and the step of the last one, and restarted from the
  state at its first changed segment: this movie's race came out of 79 s of search (177,418 trials of 85 segments,
  2.6 M steps a second).
- **The start.** After the protection's question the menu stands on PRACTICE: RACE and the 10 laps are picked at once,
  the first key in frame 868. The frame of the first key decides the random numbers the AI cars
  draw. Starts with the first key in frames 867-882 were made on Chimera and the search ran from those of frames
  868-874.
- **Chimera.** The plan was played on Chimera frame by frame through its MCP server, each of its 830 steps compared
  with the engine as it was played (all equal), and the movie was then replayed from power-on on nightlies efc71ad9
  and 414da0c9: the same memory at its end as the engine's last step.

## Possible improvements

- The same search from the starts 1-6 frames later put the last car out at steps 794, 829, 825, 835, 786 and 819
  (frames 869-874; this movie 830 from frame 868). The best, 786 steps from the first key in frame 873, would be about
  200 frames sooner than this movie (44 steps of ~4.76 frames, less the 5 frames of the later start); it was found
  after this movie was made and has not been played on Chimera.
- Each search ran for about two minutes; longer ones, or other ways to place the first wrecks, should gain more.

## Also

A second video shows the same race from cameras placed around the track and from above, drawn by the game's own
renderer at a higher resolution (every crash, in slow motion): not the movie's picture, a replay of its race.

## Thanks

To Papyrus Design Group (David Kaemmer, Richard Garcia) for the game, to the DOSBox-X developers, and to Chimera.
