One of the very first games I've ever played. A few months ago I TASed it manually, but now I come back with a vengeance. Inspired by discovering a [special trick by Marco](https://www.youtube.com/watch?v=SNV1KuZn1nQ), and armed with an AI, I decided to give it a second go.

AI Summary:

# Grand Prix Circuit (DOS) "all races" in 17:28.78 (73,505 frames)

- **Emulator:** Chimera, nightly 2026-12-07 (e37cb847), with its DOSBox-X core package b0ff679f (file SHA-1
  10000E3994D70A6E7B3B179D4C6C955B5EEA2250). Machine as in the project: a 486 at 22,000 cycles (normal core), S3 SVGA,
  32 MB, PC speaker on, Sound Blaster Pro 2, no hard disk, no joystick or mouse, disk data rates unlimited (-1). The game
  runs in its EGA build (`GPEGA`), 320x200 at 70.086 Hz.
- **Game file:** `disk1.img` (720 KB floppy, SHA-1 963dada6aab318723b174b21aad86c90ca7b272a), the same as 6789M's.
- **Movie file:** `chimera_allraces_ferrari.chimeraProject`, 73,505 frames from power-on to the last input (a Chimera
  project: `project.json` and `input.input`; the disk is named by its SHA-1, not included).
- **Improves [6789M]** (eien86, 24:23.553, 102,575 frames, BizHawk 2.11 with its DOSBox-X core) by **29,070 frames
  (6:54.77)**.
- **Goals:** all 16 sessions of the championship (8 Grands Prix, each a qualifying lap and a race), the same options as
  6789M (all handicaps and driving assists off, the hardest difficulty) but the Ferrari instead of the McLaren MP4/4;
  fastest time (the movie's length); uses game glitches.

## What changed

- **The Ferrari and the clutch trick.** The Ferrari has a manual gearbox. Holding the clutch (A) in 1st gear while
  accelerating keeps 1st gear's force, 2.5 times 5th gear's, on the car: the engine's force is applied even with the
  clutch in, and the gear does not change while the shift debounce stays set. A one-callback release re-ties the RPM
  to the speed without shifting. Pumping it carries the car to the speedometer's top (255) on every straight and keeps
  it there: at Suzuka the game's own results give 255 as our highest speed and 219 as our average (6789M's McLaren: 214 and 160).
- **Racing lines.** Each session was searched with a beam search over our recompiled race code (every input each 10 Hz
  game tick: steering, throttle, brake, the clutch and shifts), starting from the machine state the previous session
  left. The finishing rules come from the code: no engine over-rev at the line (a low gear at speed blows the engine
  and the results never come), and no car-to-car contact (the emulator decides those, so each race was replayed there).
- **Stopping at once: a speed overflow.** After the line the game drives the car itself and ends the session only when
  the 16-bit speed word is 0: 6789M's car brakes for 3,688 frames in all. The acceleration is added to the speed word
  without a carry check, so a positive acceleration at speed 255 on the finishing tick wraps the speed to a few units:
  the car stops on the spot. Ten sessions end so; the other six stop 2 to 8 ticks after the line. The search took the
  shortest finish plus stop, even where that crosses the line a tick or two later (the objective is the movie's length,
  so a few official times are a tenth or two slower than they could be): 175 frames of stopping in all.
- **Menus.** The game reads one key slot; each screen flushes it as it starts. Every key comes as early as the screen
  takes it: about 660 frames over the title menus, the 15 sets of screens between the sessions and the ending. The
  screens themselves are faster in Chimera (see "The emulators").
- **The official times** (the game's own, read from the HUD on the last race frame) add up to 15:08.3, against 6789M's
  20:48.2: 8,987 race-clock ticks against 12,398.

## Race by race

Each line runs from the previous one's end: a session's line from its start (the first frame of play after the
countdown) to its finish (mode 7, the line crossed); the next line from there to the next session's start (the stop,
the results, the standings and the next session's screens). The columns give each movie's frame at the end of the
line, the lengths, the gain and the running total. The comparison video syncs at the same frames.

| Stage | 6789M end | New end | 6789M length | New length | Gain | Total | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| power-on to race 1's start | 1,557 | 1,194 | 1,557 | 1,194 | +363 | +363 | the same menus (Ferrari instead of McLaren), keys as early as Chimera takes them; Chimera's loads are shorter |
| 1. Brazil qualifying: the line | 7,670 | 5,300 | 6,113 | 4,106 | +2,007 | +2,370 | 59.2 (6789M 1:27.8): 586 callbacks of the race clock (6789M 873) |
| 1. stop, results, menus | 8,433 | 5,850 | 763 | 550 | +213 | +2,583 | to race 2's start |
| 2. Brazil race: the line | 14,625 | 9,969 | 6,192 | 4,119 | +2,073 | +4,656 | 59.4 (6789M 1:28.9): 588 callbacks of the race clock (6789M 884) |
| 2. stop, results, menus | 15,508 | 10,583 | 883 | 614 | +269 | +4,925 | to race 3's start |
| 3. Monaco qualifying: the line | 19,802 | 13,427 | 4,294 | 2,844 | +1,450 | +6,375 | 41.2 (6789M 1:01.8): 406 callbacks of the race clock (6789M 613) |
| 3. stop, results, menus | 20,605 | 13,963 | 803 | 536 | +267 | +6,642 | to race 4's start |
| 4. Monaco race: the line | 24,954 | 16,779 | 4,349 | 2,816 | +1,533 | +8,175 | 40.8 (6789M 1:02.6): 402 callbacks of the race clock (6789M 621) |
| 4. stop, results, menus | 25,878 | 17,363 | 924 | 584 | +340 | +8,515 | to race 5's start |
| 5. Canada qualifying: the line | 30,759 | 20,901 | 4,881 | 3,538 | +1,343 | +9,858 | 51.1 (6789M 1:10.3): 505 callbacks of the race clock (6789M 697) |
| 5. stop, results, menus | 31,590 | 21,436 | 831 | 535 | +296 | +10,154 | to race 6's start |
| 6. Canada race: the line | 36,492 | 24,960 | 4,902 | 3,524 | +1,378 | +11,532 | 50.9 (6789M 1:10.5): 503 callbacks of the race clock (6789M 700) |
| 6. stop, results, menus | 37,459 | 25,554 | 967 | 594 | +373 | +11,905 | to race 7's start |
| 7. Detroit qualifying: the line | 42,514 | 28,980 | 5,055 | 3,426 | +1,629 | +13,534 | 49.5 (6789M 1:12.7): 489 callbacks of the race clock (6789M 722) |
| 7. stop, results, menus | 43,384 | 29,558 | 870 | 578 | +292 | +13,826 | to race 8's start |
| 8. Detroit race: the line | 48,847 | 33,033 | 5,463 | 3,475 | +1,988 | +15,814 | 50.2 (6789M 1:18.5): 496 callbacks of the race clock (6789M 780) |
| 8. stop, results, menus | 49,823 | 33,658 | 976 | 625 | +351 | +16,165 | to race 9's start |
| 9. Britain qualifying: the line | 55,054 | 37,512 | 5,231 | 3,854 | +1,377 | +17,542 | 55.6 (6789M 1:15.3): 550 callbacks of the race clock (6789M 747) |
| 9. stop, results, menus | 55,895 | 38,107 | 841 | 595 | +246 | +17,788 | to race 10's start |
| 10. Britain race: the line | 60,966 | 41,960 | 5,071 | 3,853 | +1,218 | +19,006 | 55.6 (6789M 1:12.9): 550 callbacks of the race clock (6789M 724) |
| 10. stop, results, menus | 62,022 | 42,688 | 1,056 | 728 | +328 | +19,334 | to race 11's start |
| 11. Germany qualifying: the line | 68,411 | 47,697 | 6,389 | 5,009 | +1,380 | +20,714 | 1:12.1 (6789M 1:31.7): 715 callbacks of the race clock (6789M 912) |
| 11. stop, results, menus | 69,231 | 48,321 | 820 | 624 | +196 | +20,910 | to race 12's start |
| 12. Germany race: the line | 75,553 | 53,365 | 6,322 | 5,044 | +1,278 | +22,188 | 1:12.6 (6789M 1:30.8): 720 callbacks of the race clock (6789M 902) |
| 12. stop, results, menus | 76,581 | 54,078 | 1,028 | 713 | +315 | +22,503 | to race 13's start |
| 13. Italy qualifying: the line | 81,891 | 58,429 | 5,310 | 4,351 | +959 | +23,462 | 1:02.7 (6789M 1:16.3): 621 callbacks of the race clock (6789M 758) |
| 13. stop, results, menus | 82,768 | 58,996 | 877 | 567 | +310 | +23,772 | to race 14's start |
| 14. Italy race: the line | 88,070 | 63,340 | 5,302 | 4,344 | +958 | +24,730 | 1:02.6 (6789M 1:16.3): 620 callbacks of the race clock (6789M 757) |
| 14. stop, results, menus | 89,165 | 64,035 | 1,095 | 695 | +400 | +25,130 | to race 15's start |
| 15. Japan qualifying: the line | 95,191 | 68,386 | 6,026 | 4,351 | +1,675 | +26,805 | 1:02.7 (6789M 1:26.5): 621 callbacks of the race clock (6789M 860) |
| 15. stop, results, menus | 96,070 | 68,954 | 879 | 568 | +311 | +27,116 | to race 16's start |
| 16. Japan race: the line | 102,010 | 73,262 | 5,940 | 4,308 | +1,632 | +28,748 | 1:02.1 (6789M 1:25.3): 615 callbacks of the race clock (6789M 848) |
| 16. stop, results, the end | 102,575 | 73,505 | 565 | 243 | +322 | +29,070 | to the last input (the High Scores screen takes the last Enter, as in 6789M) |

Racing (start to the line, 16 sessions): 62,962 frames against 6789M's 86,840 (+23,878). Everything else: 10,543 against 15,735 (+5,192).

## The emulators

6789M plays in BizHawk 2.11; this movie in Chimera's DOSBox-X core, the emulator it is made for. Both run the game at
70.086 Hz from power-on with the same disk. The races play the same in both: the race code runs on the game's own 10 Hz
clock, and every session of this movie replays tick for tick in our recompiled race code (0 differences), as the
BizHawk version of this run did there. The machines differ in how fast they load the game's screens. With the same
keys, the BizHawk version of this run (6789M's key timings, the Ferrari, 76,807 frames) reached race 1's start at frame
1,553 and spent 10,205 frames between the sessions' results and the next starts; in Chimera the same keys reach race 1
at 1,394 and the screens between sessions take about 9,335 frames (8,931 after the key moves). So about 1,000 frames
(about 14 s) of the 29,070 come from the emulator, and about 28,000 from the inputs:

| Where | 6789M | New | Gain | From |
|---|---:|---:|---:|---|
| racing, start to the line | 86,840 | 62,962 | +23,878 | the inputs: 3,411 fewer race-clock ticks |
| stopping, the line to the results | 3,688 | 175 | +3,513 | the inputs: the speed overflow and the finishes |
| power-on, the screens between sessions, the end | 12,047 | 10,368 | +1,679 | about 660 the keys, about 1,000 Chimera's faster loads |

## Verification

- The movie replays in Chimera nightly e37cb847 from power-on: every session's finish on its predicted frame (mode 7
  at the 16 race-end frames above, no crash and no blown engine), the same sequence of game modes as the BizHawk
  version of the run, and the championship won: eien86 first at all 8 Grands Prix with 72 points. The last input is
  the Enter that the High Scores screen takes as it opens: the screen is drawn on the first frame after it, shows for
  three frames, and the final standings replace it from the fourth.
- Every session was checked against our race code tick by tick in Chimera: 0 differences.

## Possible improvements

- The movie ends as 6789M does, on the Enter that the High Scores screen takes after the last race. Ending on the
  Enter that closes race 16's results would be about 71 frames shorter, but it would not end at the same point.
- Each session's line comes from a beam search of limited width, and each session starts from the state the previous
  one left: a different finish can change the next session's start (the other cars' places and the countdown's
  phase).

[6789M]: https://tasvideos.org/6789M
