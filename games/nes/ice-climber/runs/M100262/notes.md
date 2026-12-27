Daniel: if you want to regain the 1st author position, you'll have to defeat my new solution muahahaha

# NES Ice Climber "1 player" in 17:58.640 (64,825 frames)

**Author:** eien86 , danielx
**Emulator:** BizHawk 2.11.1, NesHawk core (default sync settings, one standard controller; also verified identically on QuickerNesHawk)  
**ROM:** `Ice Climber (U) [!].nes` (SHA-1 `09D97003BF9D676F24A75CF3E1DCED28CDA3BE59`)  
**Movie:** `iceClimber-64825.chimeraProject` / `iceClimber-64825.bk2` (`64,825` frames, `207` lag frames, `0` deaths, `32/32` condors)  
**Improves:** [M100234] by danielx (`64,935` frames, `18:00.471`) by **110 frames (1.830 seconds)** — breaking the 18-minute barrier with **0 of 32 mountains slower** (`10` faster, `22` tied) — and [10883S] by Noxxa (`65,650` frames, `18:12.368`) by **825 frames (13.727 seconds)**  
**Goals:** 1-player mode, all 32 mountains, catching the condor on every bonus stage. Timing ends on the last active input (`f = 64,824`), matching [M100234] and [10883S]; Popo grabs the 32nd condor passively 25 frames later (`f = 64,849`), and the Mountain 32 bonus tally finishes at `f = 65,774` (`TOTAL 397520`).

## What we did

The 6502 ROM was fully disassembled and recompiled into a cycle-exact C++ core locked byte-for-byte to BizHawk 2.11.1's NesHawk and QuickerNesHawk. Every input from power-on (`f = 0`) through the end of Mountain 32 is 100% original and verified directly on NesHawk.

**The 11-frame rule and persistent cross-mountain state.** *Ice Climber* paces almost every screen transition, bonus-jingle finish, and tally completion on a global 11-frame divider (`$31`, counting down `10..0`). Saving fewer than 11 frames on a mountain only changes the next mountain's start if the grab crosses an 11-frame boundary (`$31 == 0`). Beyond the 5-byte LFSR RNG (`$18–$1C`), two hidden pieces of engine state persist across all 32 mountains and tightly couple distant stages:

1. **Frame-counter parity (`$50 & 1`):** Because `11` is odd, gaining an 11-frame quantum flips the parity entering the next mountain, shifting bonus-tally cadence and moving-cloud alignment downstream.
2. **Uncleared cloud/conveyor fractional accumulators (`$07C0–$07CA`):** Between mountains, the game clears `$0790–$07BD` but never clears the 11 fractional subpixel accumulators for floor conveyors (`$07C0–$07C6`) and moving clouds (`$07C7–$07CA`). A 1-frame Hold-the-Catch delay inside one bonus stage shifts those subpixel phases for every later mountain.

**Decoupled statistical search and global 32-mountain planning.** Rather than progressing greedily one mountain at a time, we decoupled layout discovery from power-on RNG stitching:

- For each mountain, we harvested diverse libraries of climb layouts, minimal-brick corridors, and bonus ascents—along with Hold-the-Catch variations and 1-frame summit stalls that trade zero net frames for different downstream cloud remainders.
- A global dynamic program over all 32 mountains selected the shortest valid carry-over chain across `(frameCounter & 1, cloudFracPos[0..10])` under the hard constraint that no mountain is slower than [M100234].
- Finally, the chosen chain was stitched from power-on by steering the joypad-read routine (`$CB25`, adding 9 CPU cycles per pressed button in `{A, B, Select}`) across non-interactive jingle and tally frames before each mountain loads, and re-optimizing bonus ascents live on the exact stitched summits.

**Where the 110 frames over [M100234] come from (10 mountains × 11 frames each):**

- **Layout-4 bonus-cloud fractional phase (`Mountain 04` +11f, `Mountain 28` +11f):** Carrying `$07C9 ∈ {0xC0, 0xE0}` into Right-exit Layout-4 bonus stages shaves a decisive single frame off bonus ascent (`473f` on Mountain 04, `471f` on Mountain 28), pushing both stages across an 11-frame quantum. Taking Mountain 04 in `2,030f` also flips Zone 1 parity, unlocking Mountains 04, 08, and 10 together.
- **Leftmost Floor 2 cloud manipulation (`Mountain 08` +11f):** Manipulating Floor 2's initial moving-cloud spawn (`$078D ∈ [0x80..0x83]`) alongside an aligned four-ceiling gap corridor directly from power-on saves 11 frames (`640f` climb + `454f` bonus).
- **Zero-vegetable tally economy (`Mountain 10` +11f, `Mountain 15` +11f, `Mountain 16` +11f, `Mountain 27` +11f):** Combining minimal-brick climbs (`1` brick) with zero-vegetable bonus routes drops tally duration to `581f` while matching or beating climb/bonus pace (`514f` climb on Mountain 10, `409f` bonus on Mountain 15).
- **Faster climbs and bonuses (`Mountain 01` +11f, `Mountain 13` +11f, `Mountain 20` +11f):** Faster left-side bonus ascent on Mountain 01 (`490f` vs `499f`), an 8-frame faster climb on Mountain 13 (`579f` vs `587f`), and an earlier Floor 7×8 synodic moving-cloud cycle on Mountain 20 (`763f` climb vs `785f`).

## By mountain

Frames elapsed during each segment, measured from power-on (`f = 0`) to each mountain's start of play (`gameState == 1`, `gameSubState == 1`) and through the last active input frame, taken from BizHawk 2.11.1 NesHawk replays of both movies (the comparison video shows the 10 improved mountains synced at the same start-of-play points):

| Segment | M100234 (danielx) | Ours (eien86) | Diff (frames) | Cum. Lead |
|---|---:|---:|---:|---:|
| Boot | 605 | 605 | +0 | +0 |
| Mountain 01 | 2,041 | 2,030 | +11 | +11 |
| Mountain 02 | 2,030 | 2,030 | +0 | +11 |
| Mountain 03 | 2,173 | 2,173 | +0 | +11 |
| Mountain 04 | 2,041 | 2,030 | +11 | +22 |
| Mountain 05 | 1,986 | 1,986 | +0 | +22 |
| Mountain 06 | 2,140 | 2,140 | +0 | +22 |
| Mountain 07 | 1,975 | 1,975 | +0 | +22 |
| Mountain 08 | 2,019 | 2,008 | +11 | +33 |
| Mountain 09 | 1,975 | 1,975 | +0 | +33 |
| Mountain 10 | 1,986 | 1,975 | +11 | +44 |
| Mountain 11 | 2,228 | 2,228 | +0 | +44 |
| Mountain 12 | 2,107 | 2,107 | +0 | +44 |
| Mountain 13 | 1,986 | 1,975 | +11 | +55 |
| Mountain 14 | 2,140 | 2,140 | +0 | +55 |
| Mountain 15 | 1,887 | 1,876 | +11 | +66 |
| Mountain 16 | 1,909 | 1,898 | +11 | +77 |
| Mountain 17 | 2,030 | 2,030 | +0 | +77 |
| Mountain 18 | 2,063 | 2,063 | +0 | +77 |
| Mountain 19 | 2,173 | 2,173 | +0 | +77 |
| Mountain 20 | 2,228 | 2,217 | +11 | +88 |
| Mountain 21 | 1,964 | 1,964 | +0 | +88 |
| Mountain 22 | 2,052 | 2,052 | +0 | +88 |
| Mountain 23 | 1,887 | 1,887 | +0 | +88 |
| Mountain 24 | 2,052 | 2,052 | +0 | +88 |
| Mountain 25 | 2,118 | 2,118 | +0 | +88 |
| Mountain 26 | 2,096 | 2,096 | +0 | +88 |
| Mountain 27 | 2,151 | 2,140 | +11 | +99 |
| Mountain 28 | 1,975 | 1,964 | +11 | +110 |
| Mountain 29 | 1,931 | 1,931 | +0 | +110 |
| Mountain 30 | 2,151 | 2,151 | +0 | +110 |
| Mountain 31 | 1,898 | 1,898 | +0 | +110 |
| Mountain 32 | 938 | 938 | +0 | +110 |
| **Total** | **64,935** | **64,825** | **+110** | **+110** |

## Verification

Our movie and [M100234] were replayed headless from power-on on BizHawk 2.11.1's NesHawk core (`ControllerNES` on Port 1, Port 2 and Famicom expansion unplugged), QuickerNesHawk, and our recompiled C++ core. All three emulators produced **0 bytes difference** across every 2 KB RAM frame of our `65,785`-frame verification trace (`134,727,680` bytes total, SHA-256 `8f1f47a44cd8a677e322b112b3b589903bebb6577ffec06de5ccaaa671012157`), verifying all `64,825` active frames through the final input (`f = 64,824`), the passive Mountain 32 condor grab (`f = 64,849`), and the completed Mountain 32 bonus tally (`f = 65,774`), with `0` deaths and `32/32` condors grabbed. The `.bk2` input log round-tripped identically against the verified input sequence (`64,825` frames).

[M100234]: https://toolassisted.run/runs/M100234/
[10883S]: https://tasvideos.org/10883S
