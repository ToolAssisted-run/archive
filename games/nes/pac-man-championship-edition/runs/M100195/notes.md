I beat this record again with the help of several AI agents and my jaffanator servers. It took a while!

# AI Summary

# Pac-Man Championship Edition (NES) "maximum score, Normal" (833450) in 5:10.12 (18,638 frames)

- **Emulator:** BizHawk 2.11, NesHawk core. One standard controller in the left port and nothing in the right; every
  other sync setting is at its default. These are the settings of [7061M]'s movie file.
- **Game:** `Pac-Man - Championship Edition (USA, Europe) (Namco Museum Archives Vol 1).nes`, SHA-1
  `90AB4682C1CFBE78D9E32BAFF37600B0114F6E74`.
- **Movie file:** `pacman-ce-833450.bk2`, 18,638 frames from power-on to the last input. Play ends on frame
  18,678 with the final score, and the results screen is complete on frame 19,347.
- **Improves [7061M]** (eien86, WarHippy & Twisted_Eye: 772,900 points, 18,659 frames, 5:10.47, BizHawk 2.11)
  by **60,550 points** (7.8%). Both movies run on the same emulator and core with the same settings, and both
  play Normal mode to the end of its five-minute clock.
- **Length.** The game decides it. Its clock has 18,300 ticks from the first frame of play, which is frame 359 in
  both movies (the 359 frames before it are the same inputs in both: the title screen and the menu), and it shows
  a second for every 61 ticks. Play lasts 18,320 frames in the new movie and 18,315 in 7061M: the clock does not
  tick on 20 and 15 of them, and nothing moves on those. The new movie's last input comes 21 frames
  earlier than 7061M's. That is a property of its ending, not a goal.
- **Goal:** aims for maximum score.

## The two scores

The parts are those of the game's results screen, which both encodes end on.

| | 7061M | New | Difference |
|---|---:|---:|---:|
| Dots | 137,350 | 128,050 | -9,300 |
| Fruit | 208,350 | 185,400 | -22,950 |
| Ghosts | 427,200 | 520,000 | +92,800 |
| **Total** | **772,900** | **833,450** | **+60,550** |
| Ghosts eaten | 137 | 166 | +29 |
| Fruit taken (each renews half of the maze) | 49 | 46 | -3 |
| Energizers eaten | 70 | 66 | -4 |
| Dots eaten | 2,847 | 2,661 | -186 |
| Tiles walked | 4,092 | 3,812 | -280 |
| Frames moving / frozen by a capture / standing | 14,217 / 4,086 / 12 | 13,299 / 4,959 / 62 | |
| Ghost house exit in use (share of the unfrozen frames) | 65.2% | 82.1% | |
| Ghosts released by the house | 138 | 167 | +29 |

The new movie gives up three half-mazes and their fruit for 29 more ghosts. Neither movie ever lets the ghost
chain reset, so in both the first seven ghosts pay 400 to 2,800 and every later one 3,200.

## Through the five minutes

Each row is the frame on which a movie's clock first shows the value on the left. The last row is the end of play;
its lead is the difference of the final scores. The comparison video plays both movies frame for frame from power-on
with the same lead under the new one, counted on every frame.

| Clock | 7061M score | New score | Lead | 7061M ghosts | New ghosts | 7061M fruit | New fruit |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4'30 | 43,990 | 43,990 | 0 | 15 | 15 | 4 | 4 |
| 4'00 | 111,200 | 113,500 | +2,300 | 30 | 32 | 9 | 8 |
| 3'30 | 168,900 | 183,850 | +14,950 | 40 | 47 | 14 | 13 |
| 3'00 | 244,300 | 259,300 | +15,000 | 58 | 65 | 16 | 15 |
| 2'30 | 318,950 | 335,250 | +16,300 | 73 | 82 | 20 | 18 |
| 2'00 | 401,700 | 430,150 | +28,450 | 84 | 98 | 27 | 25 |
| 1'30 | 488,350 | 534,200 | +45,850 | 96 | 117 | 33 | 31 |
| 1'00 | 572,950 | 619,150 | +46,200 | 110 | 131 | 37 | 35 |
| 0'30 | 666,300 | 712,900 | +46,600 | 124 | 148 | 42 | 39 |
| 0'00 | 772,900 | 833,450 | +60,550 | 137 | 166 | 49 | 46 |

The two movies part on the first frame of play. The new one is behind on 657 of its 18,320 frames of play,
all of them before frame 2,569 and never by more than 3,260 points; the equal scores at 4'30 are where
the two cross.

## What we did

- **An engine of our own.** We decompiled the game and rebuilt it as a C++ engine that plays it frame for frame,
  about eleven times as fast as QuickerNES on one thread. Its score is NesHawk's on every frame of play of both
  movies. It can still disagree with NesHawk about a lag frame, and one search result was thrown out for that, so a
  score counted only after BizHawk 2.11's NesHawk core had reproduced it from power-on.
- **A beam search of our own.** The search keeps a set of game states on every frame (1,600,000 in the searches
  that found the record's line), tries every move from each, and ranks the results by an estimate of the final
  score: the score so far, a plan for the dots and fruit that still fit in the time left, a worth for every ghost
  by what it is doing (frightened and within reach, waiting in the house, returning as eyes), and charges for the
  frames a capture is about to freeze, for a risk to the chain and for an idle ghost house. The states are ranked
  within groups by where the ghosts are and by the route taken, so that one line of play cannot fill the beam.
- **Fewer moves, on purpose.** A reversal is tried only right after a dot, inside a capture freeze and right after
  an energizer, and a turn only on the first frame the game accepts it. Without these rules the beam fills up with
  copies of one line that are a frame or a tile behind it.
- **Endings.** Up to 1,600,000 states a search ends one ghost higher for every fourfold width, and it still leaves
  an ending that can be improved. So each wide search's movie was kept in the beam of further searches, which look
  for lines that leave it late and end higher. The record's line came out of its wide search at 829,900 with 165
  ghosts. Those searches took it to 830,450, then found an ending that leaves it at frame 15,068 for a 166th ghost
  (832,900), and then took that ending to 833,450.
- **7061M was not an input.** The searches that led to the movie started from the first frame of play and were
  never shown the published movie, and the two movies part on that frame. (The best movie that keeps 7061M's
  opening, its first 8,470 frames, reaches 810,550.)
- **Scale.** 3,879 searches, 60 of them a million states wide or more, expanded about 2.1 trillion
  game states in 366 hours of search time, many of them side by side, on one machine with 192 cores.

## How the play differs

- **Ghosts pay more per frame than mazes.** At the top of the chain a ghost pays 3,200 points and freezes the game
  for 30 ticks of the clock. Half a maze takes about 290 moving frames and pays its dots and a fruit of at most
  7,650. So 7061M's plan of clearing mazes fast pays less than eating ghosts whenever there is one to eat.
- **The ghost house sets the limit.** It lets one ghost out at a time, at best one every 66 to 78 unfrozen frames,
  and a ghost has to come out before it can be eaten again. The new movie keeps the exit in use 82.1% of the
  unfrozen time, against 65.2% in 7061M, and gets 167 ghosts out of it against 138.
- **The same clock, spent differently.** The new movie moves on 13,299 frames and is frozen by captures on
  4,959; 7061M moves on 14,217 and is frozen on 4,086.
- **The ending.** The last input is a turn up, 40 frames before the end of play. It takes the 165th ghost
  9 frames later and the 166th on the last tick of the clock, on the frame after the freeze of the 165th ends.

## Possible improvements

- One more ghost with the same 46 half-mazes would be worth about 836,000. The searches produced 117 different
  endings with 166 ghosts and none with 167: the nearest is about 70 frames short. A search four times as wide
  (6,400,000 states) found nothing more.
- The ghost house would allow about 177 ghosts in five minutes if its exit were never idle. Movies that came close
  to that number lost more in mazes than they gained.

## Verification

- The movie's 18,638 rows replay from power-on on BizHawk 2.11's NesHawk core, run headless from BizHawk's own
  assemblies, to 833,450. The encode was captured the same way, with idle frames after the last input, through
  the results screen.
- 7061M's 18,659 rows replay the same way to 772,900.
- The `.chimeraProject` of the movie plays in Chimera (nightly 2026-12-09, d36d3e54) on the quickerNES core package
  143c59f9 with NesHawk's score at frames 100, 5,000, 12,000 and 18,638, and with idle frames after it to
  833,450.

Thanks to WarHippy and Twisted_Eye, the co-authors of [7061M].

[7061M]: https://tasvideos.org/7061M
