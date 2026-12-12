I always wanted to see how this game would be played in its entiret by somebody that knew how to. I was never able to complete even 5 laps without crashing like an idiot. So now I got help from an AI agent to make a TAS that would otherwise take hundreds of hours to make by hand.

- It helped me to find the best car setup. There are so many things that can be adjusted, that you need to be a mechanic IRL to understand them. 
- It found the best racing lines and ran all 200 laps in a few days, instead of me taking a few months and probably not even being able to win the race.

# AI Summary

# Indianapolis 500: The Simulation (DOS) "200 laps" in 2:14:21.45 (564997 frames)

## The movie

- **Game**: Indianapolis 500: The Simulation (Papyrus Design Group / Electronic Arts, 1989), the DOS version on one 720 KB disk (`Disk1.ima`, sha1 `aa21e32da1c091a9302de80f1c4285fc085e353d`; `INDY.EXE` dated 1993-02-19, md5 `1d2a43fee6a009aa1707e97ad0705cd6`).
- **Emulator**: Chimera (nightly efc71ad9) with its DOSBox-X core (chimera-core-dosbox-x, DOSBox-X 2026.12.01) built from the branch `analog-joystick` (commit ee84dff on 83f4813a): it adds analog joystick axes and a Start Command setting (below). Settings: the default machine (1993 IBM PS/2 53 SLC2 486), joystick 1 on, joystick 2 off, Start Command `INDY.EXE /R` (the game's Roland driver), MIDI device `mt32_old` (a Roland MT-32 with the v1.07 ROMs, the project's firmware: `MT32_CONTROL.ROM` sha1 `b083518fffb7f66b03c23b7eb4f868e62dc5a987`, `MT32_PCM.ROM` sha1 `f6b1eebc4b2d200ec6d3d21d51325d5b48c60252`), everything else at its default.
- **Category**: the 200-lap race, the Indianapolis 500 itself (yellow flags, car damage, pit stops), won in the least time from power-on to the player's 200th crossing of the line. Any set-up the pit panels allow, entered through the menus in the movie; the steering, throttle and brake on joystick 1 (the keyboard for the menus, the copy protection's answer, the boost and the pit crew).
- **Length**: 564997 frames, 2:14:21.45 at Chimera's frame rates (70.0866 Hz in the boot's text mode, 70.0863 Hz in the game's mode 0Dh).
- **The end**: the 200th crossing at frame 564,455 (2:14:13.72), in the lead. Esc, pressed with the crossing step's controls (frame 564,445: the step takes it after the crossing, at no cost), leads to the congratulations: three screens (on the "Speedway Indy Cam": the winning car at the checkered line, the driver celebrating with the crew, the trophy presentation), each loaded and then waiting for a key. Each of the first two is held 3.0 s from the first frame that takes a key, then Space (frames 564,724 and 564,996) brings the next; the movie ends on the last Space, and the encode holds the last screen as long.
- **No earlier movie**: this is the first TAS of the game.
- **Goals**: fastest completion of the 200-lap race; manipulates luck (the AI's incidents, and so the yellow flags, avoided by the timing of the menus and by the driving).

## The race

- Started 33rd (no qualifying: a qualifying run costs ~2,600 steps of the game's physics against the ~300-600 it takes to pass the pack), first from step 8,792 (frame 43,492); first at 92.6% of the steps.
- 6 pit stops, 0 yellow flags, 5 AI cars out of the race by the finish; the boost keys used: 1, 2, 3, 4, 5, 6, 7, 8, 9.
- The game's physics runs 15 steps a second of game time (a step every 4th tick of its 60 Hz timer); the movie is 118,310 steps from the race's start to the 200th crossing.

| laps done | step | frame | time | the last 20 laps, steps a lap | place | fuel | |
|---|---|---|---|---|---|---|---|
| 0 | 139 | 2,331 | 0:33.26 |  | 31 | 1276 | the rolling start's crossing |
| 20 | 12,007 | 58,786 | 13:58.77 | 593.4 | 1 | 509 |  |
| 40 | 23,914 | 115,424 | 27:26.88 | 595.4 | 1 | 852 |  |
| 60 | 35,793 | 171,931 | 40:53.13 | 594.0 | 1 | 1202 |  |
| 80 | 47,432 | 227,296 | 54:03.09 | 582.0 | 1 | 391 |  |
| 100 | 59,387 | 284,164 | 1:07:34.49 | 597.8 | 1 | 765 |  |
| 120 | 71,258 | 340,631 | 1:21:00.17 | 593.5 | 1 | 1128 |  |
| 140 | 82,988 | 396,429 | 1:34:16.30 | 586.5 | 1 | 337 |  |
| 160 | 94,930 | 453,236 | 1:47:46.83 | 597.1 | 1 | 638 |  |
| 180 | 106,736 | 509,395 | 2:01:08.11 | 590.3 | 1 | 960 |  |
| 200 | 118,310 | 564,455 | 2:14:13.72 | 578.7 | 1 | 145 | the finish |

The stops:

| lap | steps stopped | fuel in, out | the crew's keys |
|---|---|---|---|
| 30 | 10 | 145, 1280 | refuel, 4 tires |
| 59 | 10 | 131, 1280 | refuel, 4 tires |
| 88 | 10 | 110, 1280 | refuel, 4 tires |
| 117 | 10 | 118, 1280 | refuel, 4 tires |
| 145 | 10 | 179, 1280 | refuel, 4 tires |
| 173 | 10 | 150, 1280 | refuel, 4 tires |

(steps 0-118,310: the race layer's plan; frames from Chimera, where each step's end was observed while the movie was made)

## How it was made

- **An exact engine.** `INDY.EXE` is hand-written 8086 assembly (no C runtime) packed with EXEPACK. It was unpacked,
  mapped (Ghidra, instruction coverage) and rebuilt as a C++ engine that runs the original program exactly as DOSBox-X
  does: the same memory after every BIOS and DOS service and at every frame, and the same interrupts at the same
  instructions. The engine has an interpreter with DOSBox-X's CPU timing, the PIC, PIT, keyboard, VGA, PC speaker and
  joystick models, and the game's code recompiled to C++ for speed. It was checked against an instrumented DOSBox-X
  in 21 sessions from power-on, with identical memory and pictures:
  - the menus and every panel, and qualifying;
  - the 10-, 30-, 60- and 200-lap races, with pit stops, yellow flags and damage;
  - the three teams;
  - analog joystick input.

  Those sessions included several whole 200-lap races, up to 187 billion instructions each.
- **The model the solver drives.** The car's physics runs inside the game's timer interrupt, apart from the
  rendering. A step (15 a second, about 7,900 instructions) is a function of the step before and the controls read at
  its start. The engine runs these steps alone, about 40,000 a second on a thread. Every plan was played again on the
  whole machine, and the earlier races also on DOSBox-X itself, to check it.
- **What the code says.** The decompilation documents:
  - the car: a four-wheel rigid body with tire slip and grip, a four-speed automatic gearbox, drag and downforce from
    the wings, and the fuel's mass;
  - an analytic track, and the walls of the pit lane;
  - the engine's life: it wears above an RPM threshold, scaled by the boost and its heat;
  - tire wear;
  - the AI cars' coarse model;
  - the yellow flags: an AI car's incident is a random draw in its racing routine, a few in a 200-lap race.
- **The solver.** It is purpose-built: a breadth-first search cannot see that braking before a turn pays off later.
  - *The lap*: CMA-ES over a lap policy of three periodic splines along the track: the line, a feed-forward stick
    and the pedal. The set-up's items are dimensions of the same search.
  - *The race*: a receding horizon. Every 150 steps the policy is searched again from the race's state (30
    generations of 64 trials over a lap of traffic), and the best trial's first 150 steps are kept.
    - Six pit stops are planned evenly. A pit-lap policy brakes into the box; the crew refuels and changes four
      tires.
    - When the best trial meets an AI incident, the race goes back up to 32 commits and searches with a longer
      horizon until it is past it. A yellow flag would hold the field at about 90 mph for ~4,000 steps.
  - *Stints*: each stint, from a stop to 5 laps after the next, was raced with four random seeds from the same
    start, and the fastest was kept.
- **The set-up**, entered in practice before the race:
  - rear wing 2 and front wing 1 of 0-16 (nearly the least drag);
  - gearing 14 and stagger 6;
  - tire pressures 11/20/13/20, springs 4/8/8/8, cambers 9/11/18/17;
  - March/Cosworth, the default team. Once the engine had to last the race, the three teams measured within the
    noise of the search.
- **Chimera.** Its DOSBox-X core had only a digital joystick and booted to the DOS prompt, so the core was extended:
  - Indy 500 steers by the stick's position: it times the game port's one-shot and steers by the square of the
    offset. The core gained analog stick axes (`P1/P2 Joystick X/Y`, on DOSBox-X's own scale).
  - The game seeds its random numbers from the timer at start-up. A Start Command setting starts `INDY.EXE` at boot
    on a fixed frame.

  The core's gate passes all 39 tests, including the two new ones. The start was then rebuilt on that core:
  - the copy protection asks another question there;
  - the race's Enter was chosen among 13 frames (0-12 frames late), each raced for its first 1,500 steps with two
    seeds: 5 of the 26 drives passed the pack without contact damage or an AI incident, the fastest from the
    earliest frame;
  - the race was searched again from Chimera's own memory.
- **The Roland MT-32.** The game takes its sound device only from its command line (`/R` the Roland MT-32, `/A`
  AdLib, none the PC speaker), and the device changes the start: the MT-32 driver's start-up holds the attract mode
  until frame 816 (the PC speaker's: ~734), and the protection asks yet another question. The engine's model gained the MPU-401's handshake, which the driver waits on. The race's Enter
  was chosen among 16 frames (0-15 frames late), each raced for its first 1,500 steps with two seeds: 5 of the 32
  drives passed the pack cleanly. The fastest, 9 frames late, has the same race as the PC speaker's chosen start: the
  same random numbers and the same 33 cars, but for two bytes (a flag bit and one AI car's lap counter) that change
  nothing in the player's race. So the race searched on the PC speaker's start replays unchanged, step for step, to
  the 200th crossing.
- **What the MT-32 costs.** The same race with the PC speaker reaches the 200th crossing 88 frames sooner (frame
  564,367). 15 of them are the race's Enter (6 for the MT-32's start-up, 9 for the clean race). The other 73 come
  from the game's clock. At start-up, right after the sound driver's own start-up and before any input, the game
  times one frame between two vertical retraces with the timer chip. Its clock then advances by that count, less 300,
  at each frame's timer interrupt, and a game tick passes every 19,886 counts. The MT-32's start reads 16,722 counts
  against the PC speaker's 16,724, so each of the race's 118,310 steps takes 0.012% more frames (4.75685 against
  4.75626).

  The movie was made by playing the plan on Chimera frame by frame through its MCP server, with each of its 118,311
  steps checked against the model as it was played. It was then replayed from power-on.

## Techniques and game knowledge

- **No qualifying.** The car starts 33rd and passes the field in the first laps.
- **Flat out.** A clean lap needs no brake: the throttle every step, top gear, the speed 223-238 mph
  around the lap on the set-up's grip. There is no drafting in the game: the player's car meets the others only by contact.
- **The boost** (keys 1-9) scales the engine's torque, and its wear: the search chose boost 9 for most of the race and
  the engine ended at 53 of its 150.
- **The stops.** At about 40 fuel units a lap a full tank (1,280) lasts ~32 laps. Six stops are the fewest, and the
  rear right tire wears out at about the same time. A stop (refuel and four tires: 10 steps stationary)
  costs ~165 steps over a clean lap.
- **The yellow flags avoided.** An AI car's lane choice draws the random numbers depending on the cars around it, the
  player's included. So the driving decides which AI car has an incident, and when. The search rewound past every
  incident it met, and no yellow flag waved in the race.
- **Measured and not used**: riding the walls, the pit lane as a racing line, and contact with the AI cars. None
  gained time.

## Possible improvements

- A bound from the race's parts:
  - the menus to the race's Enter;
  - 139 steps to the rolling start's crossing;
  - 200 laps at the clean pace (580.5 steps a lap);
  - six stops of ~165 steps;
  - ~100 steps through the pack.

  That gives ~117,230 steps. The movie's 118,310 is within 0.9% of it.
- The same search on our DOSBox-X oracle's start (the program starts a tick later there: another protection
  question, other random numbers, other AI incidents) reached the 200th crossing 488 steps sooner, at frame 562,104
  of that machine: each start's traffic is its own luck, and the stint search's draws decide the rest.
- More seeds a stint gain tens of steps each pass. A better lap is possible in principle, but three deeper searches
  of the line and the set-up found none.

## Thanks

To Papyrus Design Group (David Kaemmer, Richard Garcia) for the game, to the DOSBox-X developers, and to Chimera.
