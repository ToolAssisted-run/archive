# The Cycles: International Grand Prix Racing (DOS) "all races" in 45:31.13 (191,415 frames)

- **Emulator:** Chimera, nightly 2026-12-12 (414da0c9), with its DOSBox-X core package b0ff679f (file SHA-1
  10000E3994D70A6E7B3B179D4C6C955B5EEA2250). Machine: Chimera's "[1993] IBM PS/2 53 SLC2 486" preset, as in Grand Prix
  Circuit's Chimera movie: a 486 at 22,000 fixed cycles (normal core), S3 SVGA, 32 MB, Sound Blaster Pro 2, no joystick
  or mouse, disk data rates unlimited. The game runs in its EGA build (`LOADFIX GPEGA`, no arguments: the PC speaker),
  320x200 at 70.086 Hz.
- **Game files:** `cycles.img`, a 720 KB floppy (SHA-1 632e6ecc9db5760e174553b4bb4c32fd9e441125) holding the
  EXEPACK-packed EGA program (`GPEGA.EXE`, MD5 53e28cf3) and the data files, byte-identical to the 1989 master data
  disk; and `cycles.conf` (`A:`, `LOADFIX GPEGA`: the packed program dies with "Packed file is corrupt" when loaded low
  on this machine).
- **Movie file:** a Chimera project (`project.json` and `input.input`), 191,415 frames from power-on; the disk is named
  by its SHA-1, not included.
- **The first TAS of the game.**
- **Goals:** the championship won: all 15 Grands Prix, each a qualifying lap and a race of one lap, every race won; the
  hardest difficulty (level 4), the 500cc; fastest time. After the last race the lap-record "Congratulations!" box and
  the championship podium are each on screen at least 2 seconds.

## How it was made

- **A recompiled game.** The EGA program was recompiled into C (asm2c) and runs outside an emulator; its race step alone
  is the search's core, the whole program the referee, and its timing is calibrated to Chimera's machine.
- **A beam search for every session.** Each 20 Hz race step takes one of 36 inputs (throttle, brake, steering, the
  gears). A race counts only in first place, as the game's own position routine counts it. Every session was searched
  twice (a filled beam, and 64 states a bucket) from the state the previous session left, and the faster line kept.
- **The whole program has the last word.** Each line was replayed in the full recompiled program; where the riders or
  the bike parted from the race core (the riders' slopes on hilly tracks), the rest was searched again from there.
- **Chimera checked every session**: the riders and the bike at 2 and 8 frames after the finish as the recompiled
  program had them.
- **The Enters between sessions** are the latest that still start the next session as soon as it can start.

## The techniques

- **Riding the grip limit with the bike on its side.** The turn is capped by grip: the effective steering is cut to
  `(195 << 16) / speed²` (500cc), and steering past that cap costs nothing up to 511 units; only beyond it does it
  brake. The game draws the lean from the input, not from the turn, so the bike is drawn fully on its side from 1,280
  units on: through the corners the throttle stays open with the bike flat on its side.
- **Grass where it pays.** Off the road the bike loses speed/64 an entry above speed 40; the searches took the grass
  wherever the shorter line was worth it (0.6 to 16.2 % of a race's steps).
- **The launch.** The throttle is held from about 90 frames before every start, so each session starts with the engine
  at 14,000 RPM.
- **The riders.** In every race they pass the bike in the first 25 to 67 steps on their fixed schedule; the lines take
  the lead back between steps 86 and 420 and keep it to the line.

## Session by session

Frames are the movie's (Chimera's, from 0). A session runs from its start (the first frame of play) to its finish (the
line crossed); the line before it from the previous finish (the bike's stop, the results and the screens). A race step
is 0.05 s of the game's clock.

| Stage | | End frame | Frames |
|---|---|---:|---:|
| | power-on, the menus | 1,515 | 1,515 |
| 1. Japan | qualifying: 1,910 steps (1:35.50) | 8,210 | 6,695 |
| | the stop, the qualifying results, the grid | 9,187 | 977 |
| 1. Japan | race, won: 1,916 steps (1:35.80) | 15,903 | 6,716 |
| | GP 1's race: the stop, results, menus | 16,882 | 979 |
| 2. Australia | qualifying: 1,558 steps (1:17.90) | 22,343 | 5,461 |
| | the stop, the qualifying results, the grid | 23,297 | 954 |
| 2. Australia | race, won: 1,540 steps (1:17.00) | 28,695 | 5,398 |
| | GP 2's race: the stop, results, menus | 29,758 | 1,063 |
| 3. United States | qualifying: 1,178 steps (0:58.90) | 33,887 | 4,129 |
| | the stop, the qualifying results, the grid | 34,835 | 948 |
| 3. United States | race, won: 1,191 steps (0:59.55) | 39,010 | 4,175 |
| | GP 3's race: the stop, results, menus | 40,042 | 1,032 |
| 4. Spain | qualifying: 1,416 steps (1:10.80) | 45,006 | 4,964 |
| | the stop, the qualifying results, the grid | 45,838 | 832 |
| 4. Spain | race, won: 1,394 steps (1:09.70) | 50,725 | 4,887 |
| | GP 4's race: the stop, results, menus | 51,670 | 945 |
| 5. Italy | qualifying: 1,227 steps (1:01.35) | 55,972 | 4,302 |
| | the stop, the qualifying results, the grid | 56,798 | 826 |
| 5. Italy | race, won: 1,233 steps (1:01.65) | 61,120 | 4,322 |
| | GP 5's race: the stop, results, menus | 62,152 | 1,032 |
| 6. West Germany | qualifying: 1,820 steps (1:31.00) | 68,531 | 6,379 |
| | the stop, the qualifying results, the grid | 69,426 | 895 |
| 6. West Germany | race, won: 1,824 steps (1:31.20) | 75,819 | 6,393 |
| | GP 6's race: the stop, results, menus | 76,854 | 1,035 |
| 7. Austria | qualifying: 1,311 steps (1:05.55) | 81,450 | 4,596 |
| | the stop, the qualifying results, the grid | 82,369 | 919 |
| 7. Austria | race, won: 1,306 steps (1:05.30) | 86,947 | 4,578 |
| | GP 7's race: the stop, results, menus | 87,971 | 1,024 |
| 8. Yugoslavia | qualifying: 1,396 steps (1:09.80) | 92,864 | 4,893 |
| | the stop, the qualifying results, the grid | 93,777 | 913 |
| 8. Yugoslavia | race, won: 1,404 steps (1:10.20) | 98,698 | 4,921 |
| | GP 8's race: the stop, results, menus | 99,740 | 1,042 |
| 9. Holland | qualifying: 1,869 steps (1:33.45) | 106,291 | 6,551 |
| | the stop, the qualifying results, the grid | 107,238 | 947 |
| 9. Holland | race, won: 1,916 steps (1:35.80) | 113,953 | 6,715 |
| | GP 9's race: the stop, results, menus | 114,973 | 1,020 |
| 10. Belgium | qualifying: 1,843 steps (1:32.15) | 121,433 | 6,460 |
| | the stop, the qualifying results, the grid | 122,273 | 840 |
| 10. Belgium | race, won: 1,885 steps (1:34.25) | 128,880 | 6,607 |
| | GP 10's race: the stop, results, menus | 129,872 | 992 |
| 11. France | qualifying: 1,432 steps (1:11.60) | 134,892 | 5,020 |
| | the stop, the qualifying results, the grid | 135,799 | 907 |
| 11. France | race, won: 1,397 steps (1:09.85) | 140,696 | 4,897 |
| | GP 11's race: the stop, results, menus | 141,756 | 1,060 |
| 12. England | qualifying: 1,389 steps (1:09.45) | 146,625 | 4,869 |
| | the stop, the qualifying results, the grid | 147,440 | 815 |
| 12. England | race, won: 1,385 steps (1:09.25) | 152,295 | 4,855 |
| | GP 12's race: the stop, results, menus | 153,338 | 1,043 |
| 13. Sweden | qualifying: 1,471 steps (1:13.55) | 158,495 | 5,157 |
| | the stop, the qualifying results, the grid | 159,398 | 903 |
| 13. Sweden | race, won: 1,492 steps (1:14.60) | 164,628 | 5,230 |
| | GP 13's race: the stop, results, menus | 165,698 | 1,070 |
| 14. Czechoslovakia | qualifying: 1,810 steps (1:30.50) | 172,042 | 6,344 |
| | the stop, the qualifying results, the grid | 172,969 | 927 |
| 14. Czechoslovakia | race, won: 1,844 steps (1:32.20) | 179,432 | 6,463 |
| | GP 14's race: the stop, results, menus | 180,501 | 1,069 |
| 15. Brazil | qualifying: 1,289 steps (1:04.45) | 185,019 | 4,518 |
| | the stop, the qualifying results, the grid | 185,919 | 900 |
| 15. Brazil | race, won: 1,310 steps (1:05.50) | 190,511 | 4,592 |
| | GP 15's race: the stop, results, the record box (2 s), lap records, final standings, the podium (2 s) | 191,414 | 903 |

Qualifying 22,919 steps (19:05.95), races 23,037 steps (19:11.85).

## The end

After GP 15's race the movie goes on to the end of the championship. GP 1-14's lap-record boxes close at once, as the
campaign's Enters had them (the Enter that closes a box comes 3 frames after the one that opens it; the box stays on
screen 41 to 49 frames, during the record's write). GP 15's ("Congratulations! You have set the best lap time!") is on
screen from frame 190,974 to 191,114, 141 frames (2.01 s). Then come the lap records and the final standings (eien86
first at all 15 Grands Prix, 300 points), and the championship podium, eien86 on the top step, from frame 191,274 to the
movie's last, 191,414 (141 frames, 2.01 s). It needs no further input.

The Enters after the race (frames 190,748, 190,972, 191,063, 191,128, 191,163) were found by Chimera runs from power-on
over every candidate frame. The screens take an Enter only at some frames, and the results sheet keeps one pressed
early. Each Enter is the latest that still brings the podium as soon as it can come, with the box on screen at least 141
frames.

## Verification

The movie was replayed in Chimera from power-on, on nightly 2026-12-07 (e37cb847), the campaign's, and on nightly
2026-12-12 (414da0c9): every session's finish as the campaign's checks had it (the riders and the bike 2 and 8 frames
after the line; mode 7; every race in first place on the HUD), GP 15's box on screen 141 frames, the podium on every
frame from its first to the movie's last.

## Possible improvements

- Every line comes from a beam search of limited width from the state the previous session left; a different finish
  changes the next session's start (the riders' phase), so the sessions are not independent.
