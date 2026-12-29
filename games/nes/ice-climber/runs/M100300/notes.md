Your turn, Daniel!!

# NES Ice Climber "1 player" in 17:58.241 (64,801 frames)

**Author:** eien86  
**Emulator:** BizHawk 2.11.1, NesHawk core (default sync settings, one standard controller; also verified identically on QuickerNesHawk)  
**ROM:** `Ice Climber (U) [!].nes` (SHA-1 `09D97003BF9D676F24A75CF3E1DCED28CDA3BE59`)  
**Movie:** `iceClimber-64801.chimeraProject` / `iceClimber-64801.bk2` (`64,801` frames, `202` lag frames, `0` deaths, `32/32` condors, `0` opposing D-pad frames)  
**Improves:** [M100269] by danielx (`64,823` frames, `17:58.607`) by **22 frames (0.366 seconds)** — with **0 of 32 mountains slower** (`1` faster by `22` frames on Mountain 26, `31` tied at the global floor) — as well as [M100262] (`64,825`f) by **24 frames**, [M100234] (`64,935`f) by **134 frames (2.230 seconds)**, and [10883S] by Noxxa (`65,650` frames, `18:12.368`) by **849 frames (14.127 seconds)**  
**Goals:** 1-player mode, all 32 mountains, catching the condor on every bonus stage. Timing ends on the last active input (`f = 64,800`), matching [M100269], [M100234], and [10883S]; Popo grabs the 32nd condor passively 29 frames later (`f = 64,829`), and the Mountain 32 bonus tally finishes at `f = 65,764` (`TOTAL 397500`).

## What we did

The 6502 ROM was fully disassembled and recompiled into a cycle-exact C++ core locked byte-for-byte to BizHawk 2.11.1's NesHawk and QuickerNesHawk. Every input from power-on (`f = 0`) through the end of Mountain 32 is 100% original and verified directly on NesHawk.

**The 11-frame rule and persistent cross-mountain state.** *Ice Climber* paces almost every screen transition, bonus-jingle finish, and tally completion on a global 11-frame divider (`$31`, counting down `10..0`). Saving fewer than 11 frames on a mountain only changes the next mountain's start if the grab crosses an 11-frame boundary (`$31 == 0`). Beyond the 5-byte LFSR RNG (`$18–$1C`), two hidden pieces of engine state persist across all 32 mountains and tightly couple distant stages:

1. **Frame-counter parity (`$50 & 1`):** Because `11` is odd, gaining an 11-frame quantum flips the parity entering the next mountain, shifting bonus-tally cadence and moving-cloud alignment downstream.
2. **Uncleared cloud/conveyor fractional accumulators (`$07C0–$07CA`):** Between mountains, the game clears `$0790–$07BD` but never clears the 11 fractional subpixel accumulators for floor conveyors (`$07C0–$07C6`) and moving clouds (`$07C7–$07CA`). A 1-frame summit stall or Hold-the-Catch delay inside one mountain shifts those subpixel phases for every later mountain.

**Decoupled constructive library, 11-slot global DP, and exact algebraic stitching.** Using a 640-thread cluster, we pushed every single mountain to its global carry-over floor:

- **Exhaustive constructive layout scanning (`ic_optgen`):** Rather than sampling RNG blindly, we exhaustively scanned all `2^24` terrain-gap patterns per layout and built clean minimal-brick climb + bonus libraries paired with exact 11-slot carry-over validity masks (`validRemMask[0..10]`).
- **Global 32-mountain carry-over DP (`plan_run.py`) & full-universe algebraic stitching (`icstitch_exact`):** A global DP over `(frameCounter & 1, cloudFracPos[0..10])` selected the shortest valid chain under the hard constraint of `0 / 32` mountains slower than [M100269], stitched live from power-on by steering the joypad-read routine (`$CB25`, `+9` CPU cycles per held button in `{A, B, Select}`) across non-interactive jingle and tally frames before each load.

**Key breakthroughs achieving `64,801` frames (`-22f` vs [M100269], `-24f` vs [M100262]):**

- **Mountain 26 (`2,074f` vs [M100269]'s `2,096f`, **-22 frames**):** Our decoupled live harvest discovered a `621f` 1-brick climb (`16` frames faster than [M100269]'s `637f` climb) paired with a `528f` zero-vegetable bonus (`5` frames faster than `533f`) and a `571f` tally — jumping **two full 11-frame quanta** ahead in a single mountain while keeping exact `p50 = 1` parity intact.
- **Mountain 02 (`2,019f`, `-11f` vs [M100262]) + Mountain 03/04 carry-over bridge:** Taking Mountain 02 in `2,019f` (`601f` climb / `526f` bonus) required flipping `$07C2: 00 -> 80` for Mountain 18 (`15` mountains later!). A surgical `+1f` summit stall on Mountain 03 (`opt_l1_c0012_st1`, zero net frames lost) restored `$07C2 = 0x80` while handing exact `c0c000c0` bonus remainders into a `475f` Right-exit Mountain 04 bonus (`2,030f`).
- **Mountain 27 -> 28 -> 31 bridge:** A `+1f` jump-hold on Mountain 27 (`2,140f`) dialed `$07C9 = 0xC0` into Mountain 28's `471f` Layout-4 bonus (`1,964f`), and a live-harvested Mountain 31 (`1,898f`, `548f` climb / `413f` bonus) set `$07C8 = 0xE0` and `p50 = 1` entering Mountain 32.
- **Mountain 32 (`936f`, `-2f` vs [M100262], tying [M100269]'s exact physical floor):** Steering Mountain 32's `439f` climb to `exitX = 110` unlocked the `[., ., L+A]` opening landing on Floor 1 at `bon+29` (`c1` spawn at `bon+42`, `c0` spawn at `bon+235`). An `8 GB` JaffarPlus laser targeting `Screen Scroll Y == 0` hit the physical `scr0 = 427` floor, and our subpixel-exact passive-flight BFS (`icm32_opt`) locked the final active input at `bonAct = 429` (`f = 64,800`), grabbing the 32nd condor passively 29 frames later (`f = 64,829`).

## By mountain

Frames elapsed during each segment, measured from power-on (`f = 0`) to each mountain's start of play (`gameState == 1`, `gameSubState == 1`, `prev gameState == 0`) and through the last active input frame, taken directly from headless BizHawk 2.11.1 NesHawk replays of both movies (the comparison video highlights Mountain 26 synced at the same start-of-play point):

| Segment | M100269 (danielx) | Ours (eien86) | Diff (frames) | Cum. Lead |
|---|---:|---:|---:|---:|
| Boot | 605 | 605 | +0 | +0 |
| Mountain 01 | 2,030 | 2,030 | +0 | +0 |
| Mountain 02 | 2,019 | 2,019 | +0 | +0 |
| Mountain 03 | 2,173 | 2,173 | +0 | +0 |
| Mountain 04 | 2,030 | 2,030 | +0 | +0 |
| Mountain 05 | 1,986 | 1,986 | +0 | +0 |
| Mountain 06 | 2,140 | 2,140 | +0 | +0 |
| Mountain 07 | 1,975 | 1,975 | +0 | +0 |
| Mountain 08 | 2,008 | 2,008 | +0 | +0 |
| Mountain 09 | 1,975 | 1,975 | +0 | +0 |
| Mountain 10 | 1,986 | 1,986 | +0 | +0 |
| Mountain 11 | 2,228 | 2,228 | +0 | +0 |
| Mountain 12 | 2,107 | 2,107 | +0 | +0 |
| Mountain 13 | 1,975 | 1,975 | +0 | +0 |
| Mountain 14 | 2,140 | 2,140 | +0 | +0 |
| Mountain 15 | 1,876 | 1,876 | +0 | +0 |
| Mountain 16 | 1,898 | 1,898 | +0 | +0 |
| Mountain 17 | 2,030 | 2,030 | +0 | +0 |
| Mountain 18 | 2,063 | 2,063 | +0 | +0 |
| Mountain 19 | 2,173 | 2,173 | +0 | +0 |
| Mountain 20 | 2,217 | 2,217 | +0 | +0 |
| Mountain 21 | 1,964 | 1,964 | +0 | +0 |
| Mountain 22 | 2,052 | 2,052 | +0 | +0 |
| Mountain 23 | 1,887 | 1,887 | +0 | +0 |
| Mountain 24 | 2,052 | 2,052 | +0 | +0 |
| Mountain 25 | 2,118 | 2,118 | +0 | +0 |
| **Mountain 26** | **2,096** | **2,074** | **+22** | **+22** |
| Mountain 27 | 2,140 | 2,140 | +0 | +22 |
| Mountain 28 | 1,964 | 1,964 | +0 | +22 |
| Mountain 29 | 1,931 | 1,931 | +0 | +22 |
| Mountain 30 | 2,151 | 2,151 | +0 | +22 |
| Mountain 31 | 1,898 | 1,898 | +0 | +22 |
| Mountain 32 | 936 | 936 | +0 | +22 |
| **Total** | **64,823** | **64,801** | **+22** | **+22** |

## Verification

Both our movie and [M100269] were replayed headless from power-on on BizHawk 2.11.1's NesHawk core (`ControllerNES` on Port 1, Port 2 and Famicom expansion unplugged), QuickerNesHawk, and our recompiled C++ core. All three emulators produced **0 bytes difference** across every 2 KB RAM frame of our `65,761`-frame verification trace (`134,678,528` bytes total, SHA-256 `487eb9d5b33e0394c91fa1b37066c2f14a3d243838d4783907247c08c8a1225d`, `lag = 202`), as well as the `65,775`-frame AV capture (`SHA-256 6ba867c830dfdd4c6a8909eab6ef7e862b54ae51a5073fb0c3bdbf5f1ddc975c`) and the `64,883`-frame [M100269] AV capture (`SHA-256 a376cf8afc2fb47c546751a7088a4141a39e7090e229620603e11e2be8bd057e`), verifying all `64,801` active frames through the final input (`f = 64,800`), the passive Mountain 32 condor grab (`f = 64,829`), and the completed Mountain 32 bonus tally (`f = 65,764`, `TOTAL 397500`), with `0` deaths, `0` opposing D-pad frames, and `32/32` condors grabbed. The `.bk2` input log round-tripped identically against the verified `64,801`-frame input sequence.

[M100269]: https://toolassisted.run/runs/M100269/
[M100262]: https://toolassisted.run/runs/M100262/
[M100234]: https://toolassisted.run/runs/M100234/
[10883S]: https://tasvideos.org/10883S
