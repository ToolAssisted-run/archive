A site-to-site snipe thanks a combination of human reasoning, AI agents, and jaffarPlus brute forcing.

I've been trying to beat this game for the longest time, with [some success](https://github.com/ToolAssisted-run/jaffarPlus/tree/master/examples/nes/iceClimber), but never got to fully get the global RNG under control. Now, thanks to Gemini fully decompiling the game and analyzing how randomness and game mechanics work precisely (also increasing jaffarPlus' performance by 10x), I was finally able to tackle it.

# NES Ice Climber "1 player" in 18:09.156 (65,457 frames)

**Author:** eien86  
**Emulator:** BizHawk 2.11.1, NesHawk core (also verified identically on QuickerNesHawk)  
**ROM:** `Ice Climber (U) [!].nes` (SHA-1 `09D97003BF9D676F24A75CF3E1DCED28CDA3BE59`)  
**Movie:** `iceClimber-65457.bk2` / `iceClimber-65457.chimeraProject` (`65,457` frames, `201` lag frames, `0` deaths, `32/32` condors)  
**Improves:** [10883S] by Noxxa (`65,650` frames, `18:12.368`) by **193 frames (3.211 seconds)**  
**Goals:** 1-player mode, all 32 mountains, catching the condor on every bonus stage. Timing ends on the last active input (`f = 65,456`), matching [10883S]'s timing rule; Popo grabs the 32nd condor passively 22 frames later (`f = 65,478`).

## What we did

The game was completely disassembled from the 6502 ROM and recompiled into a cycle-exact C++ core locked byte-for-byte to BizHawk 2.11.1's NesHawk and QuickerNesHawk. Every candidate sequence was verified on NesHawk before acceptance.

**The 11-frame rule.** *Ice Climber* paces almost every screen transition, bonus-jingle finish, and tally completion on an 11-frame divider (`$31`, counting down `10..0`). Saving 1–10 frames during a mountain climb or bonus ascent often leaves the next mountain's start unchanged unless the grab crosses an 11-frame boundary (`$31 == 0`). That slack can instead be spent deliberately before jumping into the condor to steer downstream RNG at zero net frame cost—except on Mountain 32, which ends at the final active jump into the condor so every single frame counts 1-for-1.

**Multi-line global RNG planning.** On idle frames, transitions, and unpressed airborne frames, the ROM's joypad-read routine (`$CB25`) adds 9 CPU cycles per pressed button in `{A, B, Select, Start}`, shifting how many iterations the idle-loop LFSR executes before NMI. Together with mountain-load secondary gaps (`$0500–$05D7`) and moving-cloud spawn offsets (`$E688`) locking in right before each climb begins, every button transition reshapes the upcoming mountain:

- Rather than committing to one local RNG seed per mountain, we maintained a multi-seed frontier across upstream transitions and bonus climbs, trading small local adjustments only where downstream mountain layouts or condor cycles gained multiples of 11 frames.
- **Condor turn-window manipulation:** At `condorPosX == $60`, the condor flips direction from `rng[1] & 1`. Using harmless `Select` presses in the closing frames of climb transitions and inside the bonus stage steered favorable condor approaches without delaying climbs.
- **Climb & bonus routing:** Exhaustive beam search over exact frame inputs shaved jump apexes, Floor 8/9 exit alignment (`exitX` steering for cleaner upper cloud starts), and single-cycle moving-cloud passes—notably **Mountain 07** (`+99` frames), **Mountain 15** (`+44` frames), **Mountain 24** (`+22` frames), and a single-cycle F3→F4 pass on **Mountain 30** (`+11` frames).
- **Bonus-tally economy:** Secondary-gap alignment avoided unnecessary bricks and enemy kills whenever they risked adding an extra 11-frame tally quantum.

## By mountain

Frames elapsed during each segment, measured from power-on (`f = 0`) to each mountain's start of play (`gameState == 1`, `gameSubState == 1`) and through the last active input frame, verified on BizHawk 2.11.1 NesHawk:

| Segment | 10883S (Noxxa) | Ours (eien86) | Diff (frames) | Cum. Lead |
|---|---:|---:|---:|---:|
| Boot | 605 | 605 | +0 | +0 |
| Mountain 01 | 2,085 | 2,052 | +33 | +33 |
| Mountain 02 | 2,063 | 2,052 | +11 | +44 |
| Mountain 03 | 2,184 | 2,195 | -11 | +33 |
| Mountain 04 | 2,052 | 2,063 | -11 | +22 |
| Mountain 05 | 2,019 | 2,019 | +0 | +22 |
| Mountain 06 | 2,140 | 2,140 | +0 | +22 |
| Mountain 07 | 2,096 | 1,997 | +99 | +121 |
| Mountain 08 | 2,074 | 2,074 | +0 | +121 |
| Mountain 09 | 2,008 | 2,019 | -11 | +110 |
| Mountain 10 | 2,030 | 2,030 | +0 | +110 |
| Mountain 11 | 2,239 | 2,228 | +11 | +121 |
| Mountain 12 | 2,140 | 2,129 | +11 | +132 |
| Mountain 13 | 1,975 | 2,008 | -33 | +99 |
| Mountain 14 | 2,151 | 2,140 | +11 | +110 |
| Mountain 15 | 1,942 | 1,898 | +44 | +154 |
| Mountain 16 | 1,909 | 1,898 | +11 | +165 |
| Mountain 17 | 2,052 | 2,041 | +11 | +176 |
| Mountain 18 | 2,063 | 2,063 | +0 | +176 |
| Mountain 19 | 2,184 | 2,184 | +0 | +176 |
| Mountain 20 | 2,250 | 2,272 | -22 | +154 |
| Mountain 21 | 1,975 | 1,975 | +0 | +154 |
| Mountain 22 | 2,063 | 2,052 | +11 | +165 |
| Mountain 23 | 1,909 | 1,909 | +0 | +165 |
| Mountain 24 | 2,085 | 2,063 | +22 | +187 |
| Mountain 25 | 2,140 | 2,129 | +11 | +198 |
| Mountain 26 | 2,107 | 2,107 | +0 | +198 |
| Mountain 27 | 2,162 | 2,162 | +0 | +198 |
| Mountain 28 | 1,975 | 1,986 | -11 | +187 |
| Mountain 29 | 1,931 | 1,931 | +0 | +187 |
| Mountain 30 | 2,206 | 2,195 | +11 | +198 |
| Mountain 31 | 1,898 | 1,898 | +0 | +198 |
| Mountain 32 | 938 | 943 | -5 | +193 |
| **Total** | **65,650** | **65,457** | **+193** | **+193** |

## Verification

Both movies were replayed headless on BizHawk 2.11.1's NesHawk core (`ControllerNES` on Port 1, Port 2 and Famicom expansion unplugged), QuickerNesHawk, and our recompiled C++ core. All three produced `0 bytes` difference across all 2 KB RAM frames (`65,457` active frames through the final input, `65,517` frames through the passive Mountain 32 condor grab at frame `65,478`, and `66,420` frames through the Mountain 32 bonus tally completion, with `0` gameplay deaths and `32/32` condors grabbed).

[10883S]: https://tasvideos.org/10883S
