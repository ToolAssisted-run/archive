All eight stages on **Hard difficulty** in **7,060 input frames (1:57.47)**, timed from power-on to the last input. That input stops the final reel of the Launch Pad slot machine; the ending (`$0601 = 8`) triggers 160 frames later on frame 7,220 and plays out to the Moon by itself.

Category: hard ("Complete the game on Hard difficulty as fast as possible."). Both this run and TASVideos [2293M](https://tasvideos.org/2293M) select Hard (`$0600 = 2`, `$0602 = 3`, `$0603 = 0`): 2×2 magnifying glass, 5-minute timer, widest scenes, and the Hard maze and slot tables.

## Comparison
TASVideos [2293M](https://tasvideos.org/2293M) by MESHUGGAH (2013, FCEUX 2.2.0): 7,562 input frames (2:05.83; 7,561 after FCEUX's 1-frame blank offset). This run is **502 input frames (−8.35 s) shorter** against the published count.

**Emulator caveat:** 2293M was made on FCEUX 2.2.0 (Old PPU) and desyncs on BizHawk 2.11.1 (NesHawk) inside the opening Train Station scene. Because each picture scene is generated while its cutscene runs and depends on exact CPU/PPU timing, part of the total difference may belong to the emulator. Only the two stages where the savings are directly comparable gameplay differences are paired below (both emulators run identical fixed cutscenes: 619 frames before The Subway and 370 frames before Launch Pad):

| Stage | 2293M (FCEUX) | This run (NesHawk) | Difference |
|---|---|---|---|
| The Subway (maze) | 1,340 | 992 | 348 fewer |
| Launch Pad (slot machine, to last input) | 769 | 674 | 95 fewer |

## Where the time comes from
- **The Subway (maze), 348 frames:** a fixed 93-node track graph where Waldo must visit two required marks (`$03E5` and `$03E7`) and reach the exit (`$32`); `$03E6` is a decoy. 2293M visits the decoy twice and spends 716 frames playing the maze; this run skips the decoy and clears the maze in 368 frames of play with 0 track flips and 4 hops.
- **Launch Pad (slot machine), 95 frames:** the slot reels step once every 4 frames and repeat every 24 ticks (96 frames). This run stops all three reels one cycle sooner.
- **Deliberate miss and RNG steering across scenes:** our search spends 20 extra frames in the opening menus (starting Train Station on frame 307 instead of the minimum 287), holds extra buttons on the closing press of scenes to steer `$22`, and makes one deliberate miss beside Waldo in The Fairground (frame 3,413, costing 2 frames and 1,800 off the timer) to reach a faster sequence through The City (1,013f), The Subway (992f), and The Castle (829f).

## Stage breakdown (this run, BizHawk NesHawk)
| Stage | Start frame | Length (frames) |
|---|---|---|
| Menus to Train Station | 1 | 307 |
| Train Station | 307 | 973 |
| Forest | 1,280 | 777 |
| The Cave | 2,057 | 472 |
| The Fairground | 2,529 | 1,023 |
| The City | 3,552 | 1,013 |
| The Subway | 4,565 | 992 |
| The Castle | 5,557 | 829 |
| Launch Pad (to last input) | 6,386 | 674 |

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) through the Moon ending (`$0600 = 2, $0603 = 0, $0601 = 8` on frame 7,220, remaining timer 9,261). Opposite directions are pressed together on 1 frame (Left+Right on frame 3,418, the final press of The Fairground; Up+Down on 0 frames) to steer `$22` for the next scene; 2293M uses opposing directions on 4 frames (Left+Right on 2, Up+Down on 3). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- MESHUGGAH, for TASVideos 2293M (2013).

Every input from power-on was found by our own search; none are copied.
