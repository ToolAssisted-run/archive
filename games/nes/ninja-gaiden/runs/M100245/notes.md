I always suspected I had left some frames on the table. Now our TAS is more betterer!

# Ninja Gaiden (NES, USA) — TASVideos Submission Notes (`39,082` frames, `-2f` WR)

> **Summary**: Improves the previous published record [4751M](https://tasvideos.org/4751M) / [7532S](https://tasvideos.org/7532S) (eien86 & Scumtron, `39,084` frames) by **`2` frames** (`39,082` frames, `Boot: 173f | Gameplay: 29,574f | Transitions: 9,335f`), cuts non-flinch hardware DMC DMA `$4016` glitches from **`58` (`2` in Act VI)** down to **`14` (`0` in Act VI, zero after `f=15,813`)**, and verifies **0-byte RAM parity across all `39,082` frames** on genuine **BizHawk `2.11.1` NesHawk**, **QuickerNesHawk**, and our timing-accurate C++ engine **`ngCore` (`QuickerNinjaGaiden`)**.

---

## Introduction

This movie completes *Ninja Gaiden* (NES, USA) in **`39,082` frames** (`10:50.29` @ NTSC `60.0988` fps), improving on our previous record [4751M](https://tasvideos.org/4751M) by **2 full frames** (`-1f` gameplay in `VI-3c` + `-1f` net transition across Acts II–III) while eliminating **44 of 58** hardware DPCM `$4016` controller glitches (`0` remaining in the final 23,268 frames of the run).

Rather than relying on manual local tweaking around the existing movie, this project performed a full byte-exact 6502 disassembly of the ROM, built a static-recompiled timing-accurate C++ engine (`ngCore`, parity-verified to QuickerNesHawk and BizHawk `2.11.1` NesHawk with zero byte differences over >873 million lockstep events), integrated it into **JaffarPlus** as `QuickerNinjaGaiden`, and exhaustively searched every single substage across the game plus a global Act III–VI re-optimization and `$0062` boss-tally audit (**`465` JaffarPlus runs · `10.9962 trillion` states processed · `41.92` wall-clock hours** on a 256-core server).

---

## Emulation, ROM & Verification

### ROM Information
- **Name**: `Ninja Gaiden (U) [!].nes` (`262,160` bytes, iNES Mapper 1 / `NES-SLROM-03`, `128 KB` PRG + `128 KB` CHR, `0 KB` WRAM, NTSC)
- **Full iNES SHA1**: `CA513F841D75EFEB33BB8099FB02BEEB39F6BB9C`
- **Full iNES MD5**: `0C2CCCDA6BA6CAB7BEDE0FF05E7F6852`
- **Headerless PRG+CHR SHA1**: `15F245161179AB1959B7DC20E82ADD024D23AA3D`
- **Headerless PRG+CHR MD5**: `07C1B92AE9B78F209075A8CC6D3EEBF0`

### Movie Files & Checksums
| File | Frames | Size | MD5 | SHA256 |
|---|---:|---:|---|---|
| **`NinjaGaiden_USA_WR_39082f.bk2`** *(authoritative NesHawk submission)* | `39,082` | `6,641` B | `398f5117bdbb79553b666d7e9bb17bc9` | `48ef101a5a2733618bb7e2c02f8fd9886c72ce4f660e4e4b807c95a50d8397d0` |
| `NinjaGaiden_USA_WR_39082f.fm2` *(raw-input FCEUX mirror)* | `39,082` | `586,786` B | `6ee1f1d62e0f3e2294b90e2d6b9581eb` | `2e624c3ab62c378b3055d93c49f02c6ae71e0b9cb76bf575aafedfa419f1d8b2` |
| `NinjaGaiden_USA_WR_39082f.sol` *(JaffarPlus sequence)* | `39,082` | `547,148` B | `f3bbc402536b8850bbe7af6afdbca686` | `49cd95bc77ab3460b53bd7ffe92145ff25c2da57746de6750d1805c462571943` |

### Core & Sync Settings (`.bk2`)
- **Emulator**: BizHawk `2.11.1`, **Core**: `NesHawk`, **Board**: `SxROM`, **Region**: `NTSC`
- **Controls**: Left Port `ControllerNES`, Right Port `UnpluggedNES`, Famicom Exp `UnpluggedFam`, `Famicom: false`, `InitialWRamStatePattern: null` (matches `M4751.bk2` verbatim)
- **Authoritative verification**:
  - `.bk2` and `.fm2` round-trip back to `best_act6_4a5a.sol` with **0-byte diff**.
  - Genuine **BizHawk `2.11.1` NesHawk** (`nesHawkOracle.dll`) matches **QuickerNesHawk** (`bin/nhram`) and **`jaffar-player-ng`** (`QuickerNinjaGaiden`) with **0-byte RAM diff across all `39,082` frames (`80,039,936` bytes, `lag = 33`)**.
  - Final state (`f=39,081`): `stg=$15 (21), sub=$2F (47), m2d=$00, HP=16, NP=0, WP=$00, bossHP=$00, TM=147:60, BF=$89, Hash=0xEDA267D40615FFC0BA899968E5383DB2`.
  - **Post-kill idle safety (`+600f` to `39,682` on BizHawk `2.11.1` NesHawk)**: `min_HP = 16`, `max_bossHP = 0`, `TM` counts `147 → 0`, `m2d: $00 → $C0 → $40 → $8A → $07 → $00` (ending cutscene triggers cleanly with zero further inputs).
  - *Note*: The `.fm2` export is a bit-exact raw-input mirror for reference/viewing in FCEUX tools; the **`.bk2` file is the authoritative NesHawk-verified submission**.

---

## Methodology

1. **Byte-Exact Disassembly & `ngCore`**: Every PRG bank (`bank0.s..bank7.s`) was disassembled to a byte-exact `ca65`/`ld65` build (`2048/2048` RAM bytes mapped) and statically recompiled to C++ (`ngCore`), achieving exact dot/cycle parity with QuickerNesHawk and BizHawk `2.11.1` NesHawk (including DMC DMA `$4016` controller-read conflicts and `bank3:$808E` NULL-pointer audio reads).
2. **Exact Gameplay Hashing (`709` B) & Dynamic Input Classes**: Our JaffarPlus state hash preserves all 5 code-proven parity invariants (`$0000-$001B`, `$003B`, `$0079-$007A`, `$0200-$0203`/`$0300-$03FF`/`$0400-$04FF`, and `$00BF`/`$00B5`/`$00B7-$00BE`), falling back to full state hashing on gameplay lag frames (`PC ∉ [$F104..$F108]`). Dynamic input equivalence classes collapse redundant buttons per frame (`~21` classes/frame, `100.00%` coverage / `0` missed across both `4751M` and `4812M`).
3. **Exhaustive Search Campaign**:
   - Stages 1–24 (`Boot + I-1a..VI-5a`): **`428` runs · `9.623 T` states · `2,223.67 min`**
   - Post-Stage-24 Global Audits (`Act III–VI` + `$0062` tally): **`35` runs · `1.373 T` states · `287.12 min`**
   - Initial Smoke Tests: **`2` runs · `0.009 B` states · `4.20 min`**
   - **Grand Total**: **`465` runs · `10.9962 trillion` states · `41.92 hr`**

---

## Complete 48-Substage Timing Table (`39,082f` vs. `4751M` `39,084f`)

| Stage | Ours Start | Ours Len / Trans | 4751M Start | 4751M Len / Trans | Play Δ | Trans Δ | Cum Δ (at Entry) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Boot | `0` | `173` | `0` | `173` | `0` | `0` | `0` |
| `I-1a` | `173` | `2016 / 277` | `173` | `2016 / 277` | `0` | `0` | `0` |
| `I-2a` | `2466` | `88 / 747` | `2466` | `88 / 747` | `0` | `0` | `0` |
| `II-1a` | `3301` | `970 / 23` | `3301` | `970 / 23` | `0` | `0` | `0` |
| `II-1b` | `4294` | `786 / 22` | `4294` | `786 / 22` | `0` | `0` | `0` |
| `II-1c` | `5102` | `97 / 23` | `5102` | `97 / 23` | `0` | `0` | `0` |
| `II-1d` | `5222` | `603 / 277` | `5222` | `603 / 277` | `0` | `0` | `0` |
| `II-2a` | `6102` | `621 / 22` | `6102` | `621 / 22` | `0` | `0` | `0` |
| `II-2b` | `6745` | `608 / 22` | `6745` | `608 / 22` | `0` | `0` | `0` |
| **`II-2c`** | `7375` | **`1344 / 277`** | `7375` | `1345 / 277` | **`-1`** | `0` | `0` |
| **`II-3a`** | `8996` | `82 / 748` | `8997` | `82 / 749` | `0` | **`-1`** | `-1` |
| **`III-1a`** | `9826` | `1328 / 277` | `9828` | `1327 / 278` | **`+1`** | **`-1`** | `-2` |
| **`III-2a`** | `11431` | `2030 / 277` | `11433` | `2029 / 277` | **`+1`** | `0` | `-2` |
| `III-3a` | `13738` | `85 / 744` | `13739` | `85 / 744` | `0` | `0` | `-1` |
| `IV-1a` | `14567` | `1441 / 23` | `14568` | `1441 / 23` | `0` | `0` | `-1` |
| `IV-1b` | `16031` | `75 / 22` | `16032` | `75 / 22` | `0` | `0` | `-1` |
| `IV-1c` | `16128` | `392 / 160` | `16129` | `392 / 160` | `0` | `0` | `-1` |
| `IV-2a` | `16680` | `2000 / 277` | `16681` | `2000 / 277` | `0` | `0` | `-1` |
| `IV-3a` | `18957` | `118 / 22` | `18958` | `118 / 22` | `0` | `0` | `-1` |
| `IV-3b` | `19097` | `613 / 23` | `19098` | `613 / 23` | `0` | `0` | `-1` |
| `IV-3c` | `19733` | `763 / 23` | `19734` | `763 / 23` | `0` | `0` | `-1` |
| `IV-3d` | `20519` | `555 / 277` | `20520` | `555 / 277` | `0` | `0` | `-1` |
| `IV-4a` | `21351` | `24 / 748` | `21352` | `24 / 748` | `0` | `0` | `-1` |
| `V-1a` | `22123` | `2025 / 277` | `22124` | `2025 / 277` | `0` | `0` | `-1` |
| **`V-2a`** | `24425` | `449 / 22` | `24426` | `448 / 22` | **`+1`** | `0` | `-1` |
| `V-2b` | `24896` | `465 / 23` | `24896` | `465 / 23` | `0` | `0` | `0` |
| `V-2c` | `25384` | `434 / 22` | `25384` | `434 / 22` | `0` | `0` | `0` |
| `V-2d` | `25840` | `490 / 277` | `25840` | `490 / 277` | `0` | `0` | `0` |
| `V-3a` | `26607` | `406 / 23` | `26607` | `406 / 23` | `0` | `0` | `0` |
| **`V-3b`** | `27036` | **`448 / 23`** | `27036` | `449 / 23` | **`-1`** | `0` | `0` |
| `V-3c` | `27507` | `413 / 23` | `27508` | `413 / 23` | `0` | `0` | `-1` |
| `V-3d` | `27943` | `450 / 23` | `27944` | `450 / 23` | `0` | `0` | `-1` |
| `V-3e` | `28416` | `212 / 23` | `28417` | `212 / 23` | `0` | `0` | `-1` |
| `V-3f` | `28651` | `192 / 22` | `28652` | `192 / 22` | `0` | `0` | `-1` |
| **`V-3g`** | `28865` | `235 / 158` | `28866` | `236 / 157` | **`-1`** | **`+1`** | `-1` |
| **`V-4a`** | `29258` | **`54 / 748`** | `29259` | `55 / 748` | **`-1`** | `0` | `-1` |
| **`VI-1a`** | `30060` | `1299 / 277` | `30062` | `1298 / 277` | **`+1`** | `0` | `-2` |
| `VI-2a` | `31636` | `936 / 22` | `31637` | `936 / 22` | `0` | `0` | `-1` |
| `VI-2b` | `32594` | `575 / 23` | `32595` | `575 / 23` | `0` | `0` | `-1` |
| `VI-2c` | `33192` | `75 / 22` | `33193` | `75 / 22` | `0` | `0` | `-1` |
| `VI-2d` | `33289` | `422 / 23` | `33290` | `422 / 23` | `0` | `0` | `-1` |
| `VI-2e` | `33734` | `548 / 277` | `33735` | `548 / 277` | `0` | `0` | `-1` |
| `VI-3a` | `34559` | `430 / 22` | `34560` | `430 / 22` | `0` | `0` | `-1` |
| `VI-3b` | `35011` | `133 / 23` | `35012` | `133 / 23` | `0` | `0` | `-1` |
| **`VI-3c`** | `35167` | **`1268 / 22`** | `35168` | `1269 / 22` | **`-1`** | `0` | `-1` |
| `VI-3d` | `36457` | `661 / 157` | `36459` | `661 / 157` | `0` | `0` | `-2` |
| `VI-4a` | `37275` | `62 / 747` | `37277` | `62 / 747` | `0` | `0` | `-2` |
| `VI-4b` | `38084` | `102 / 745` | `38086` | `102 / 745` | `0` | `0` | `-2` |
| `VI-5a` | `38931` | `151 / 0` | `38933` | `151 / 0` | `0` | `0` | `-2` |
| **TOTAL** | **`39,082`** | **`29,574 / 9,335`** | **`39,084`** | **`29,575 / 9,336`** | **`-1`** | **`-1`** | **`-2f` FINAL** |

---

## Act-by-Act Breakdown

### Act I (`Boot + I-1a + I-2a`, `0f` Δ)
- **`Boot` (`173f`)**, **`I-1a` (`2,016f`)**, and **`I-2a` Barbarian (`88f`)**: Ties `4751M` exactly. `I-2a` was exhaustively proven optimal with **0 dropped states** (`s2b_np0`, `584.615 M` states in `4.506 s`).

### Act II (`II-1a..II-3a`, **`-1f` Play, `-1f` Trans = `-2f` Cum at `III-1a` Entry**)
- **`II-1a..II-2b`**: Ties `4751M` across every substage (verified with `>1.3 T` states combined).
- **`II-2c` (`-1f` local!)**: Breakthrough early jump off `y=192` (`f=7,439`) with intentional `f=7,456` `UDL` (`0x0E`) subpixel adjustment lands a **13-frame Swooper short-flinch** (`f=7,516 Y=126`, peak `Y=98`, snapping onto `y=96` at `f=7,530 WX=1815.50`) — **`-2.00` raw frames (`-3.00 px`)** ahead of `4751M`. A single **`L+Start` pause frame** (`f=7,716`) flips Tosser #1's projectile RNG from `BF=$1D` (fast) to `BF=$1E` (slow), banking **`-1f` net**.
- **`II-3a` Bomberhead (`0f` play, `-1f` trans)**: Preserves `-1f` entering `III-1a` (`f=9,826`, `-2f` vs. `4751M`'s `9,828`).

### Act III (`III-1a..III-3a`, `+1f` Play / `-1f` Trans in `III-1a`, `+1f` Play in `III-2a`, `-1f` Cum at `IV-1a` Entry)
- **`III-1a`** (`1,328 / 277` vs. `1,327 / 278`) and **`III-2a`** (`2,030 / 277` vs. `2,029 / 277`): Net `0f` in `III-1a` and `+1f` in `III-2a` to navigate the tight Tosser/RNG gate while carrying **`-1f` cumulative** into Act IV.
- **`III-3a` Basaquer (`85f`, `TM=148:55`)**: Ties `4751M` at the exact mathematical minimum `TM=148`.

### Act IV (`IV-1a..IV-4a`, `0f` Local, `-1f` Cum Maintained)
- **`IV-1a..IV-1c`**, **`IV-2a` (Bird Stage, `2,000f`)**, **`IV-3a..IV-3d`**, and **`IV-4a` Kelbeross Twins (`24f`, `TM=149:60`)**: Every substage preserves the **`-1f` cumulative** lead with zero losses and `TM=149` at minimum.

### Act V (`V-1a..V-4a`, **`-2f` Cum Entering `VI-1a`**)
- **`V-1a` (`2,025f`)**: Ties `4751M` (`-1f` cum).
- **`V-2a..V-2d`**: Trades `+1f` in `V-2a` to collect **`+10` FREE Ninpo** (`NP: 55` vs. `45` entering `V-2b`, `50` vs. `40` entering `V-3a`).
- **`V-3b` (`-1f` local!)** and **`V-3g` (`-1f` play / `+1f` trans)**: Converts the `+10` NP surplus cleanly into a **`-1f` save in `V-3b`** (`448f` vs. `449f`).
- **`V-4a` Bloody Malth (`-1f` local!)**: **`54f`** vs. `4751M`'s `55f` (`TM=149:29` minimum), entering Act VI **`-2f` ahead** (`f=30,060` vs. `30,062`).

### Act VI (`VI-1a..VI-5a`, **`-1f` in `VI-3c`, `-2f` Final WR, `0` DPCM!**)
- **`VI-1a` (`1,299f`, `+1f` vs. `4751M`)**: Routed to pick up the **`ri=5` Windmill Shuriken (`$82`)** (`col 50, Y=128`), unlocking massive NP gains in Stage 22 while maintaining a `-1f` lead entering `VI-2a`.
- **`VI-2a..VI-2e` (`2,556f`, `0f` local)**: Carries **`NP = 40` (`+25` FREE NP vs. `4751M`'s `NP = 15`)** into `VI-3a` with `WP = $82` Windmill!
- **`VI-3a..VI-3b` (`0f` local)**: Burns 4 zero-cost Windmills in `VI-3b` (`NP: 40 → 20`) to eliminate leftover Ninpo tally penalties later.
- **`VI-3c` (`-1f` local!, `-2f` cum!)**: Discovered a **`col 34` wall-clip + `1`-HP boost** (`f=36,133`, `HP: 8 → 7`, `R+A` wall kick at `f=36,138`) exiting facing RIGHT. Holding **`|..|UDL.....|`** (`0x0E`, via `tbl_7_F087`) on `f=36,157..36,158` preserves full `-1.50 px/f` reverse air momentum instead of `-0.50 px/f`, locking **`-1f` locally (`1,268f` vs. `1,269f`) and `-2f` cumulatively**!
- **`VI-3d` (`0f` local)**: Hourglass freeze + `ri=8` Fire Wheel (`$80`) carry-over (`f=37,107`), landing **exact `NP = 5` (`0f` tally penalty)** and both carry-over Fire Wheel pre-hits on Masked Devil (`bhp: 16 → 14` at `f=37,285` & `f=37,291`).
- **`VI-4a` Masked Devil (`62f`, proven optimal)**: `56.201 B` states across `R`/`R+A` starts best `bhp=1`; `2` Fire Wheel pre-hits is the mathematical maximum (`4 px/f` vertical divergence).
- **`VI-4b` Jaquio (`102f`, 0-drop exhaustive proof)**: **`67.445 B` states with `0` dropped states** across ALL reachable entry inputs (`R`, `R+A/A`, `None/LR`), best `bhp=1, HP=13`.
- **`VI-5a` Demon/Jashin (`151f`, 6502 hard lower bound)**: Shrimp #1 spawns at `t=120` (`f=39,050`, `BF=$6A`), Heart drops to `Y=168` at `t=121` (`f=39,051`), and `16` rapid `D+B` sword hits at the hard 1-hit/2-frame limit land the lethal blow on **`f=39,081` with full `16/16` HP and `0` Act VI DPCM glitches**.

---

## Entertainment Additions (0-Frame Cost, 0 Added DPCM)

1. **`IV-2a` Train-Rail `L+R` Slide ("Train Mode")**:
   - Ryu holds **`L+R` (`|..|..LR....|`)** on **`1,045/1,045`** right-facing grounded train-rail frames across both `Y=192` and `Y=128` rail decks (only `f=18,063` BirdSim `L` turnaround and `f=18,107` single-frame facing-right flip remain non-`L+R`).
   - Shifting the midair `+10 NP` lantern slash by 2 frames (`f=18,483 → f=18,481`) re-aligns `$003B` so **zero DPCM glitches** occur after `f=15,813` (`14` total, `0` Act VI).

2. **Post-Boss Victory Climbs & Rapid Air-Slashes (`I-2a..VI-4b`)**:
   - Every single preceding boss defeat climbs as high as safely possible while unleashing continuous rapid attacks (`VI-5a` Jashin is untouched so total movie length remains strictly `39,082` frames; all post-tally transitions remain idle except cutscene-skip `Start` presses and `best_act6_4a5a`'s original `f=21,825 D`).
   - **6502 Carry-Over Discovery (`IV-4a → V-1a`)**: Killing Kelbeross with Spin Slash (`anim=$07`) leaves `$0091/$0092 = $20/$20` (32 px vertical sword hitbox), which `V-1a` requires at `f=22,228` (`dy=29 px` kill on `s7`). Pressing `B` in `IV-4a` overwrites `$0091/$0092` to `$18/$10` (or `$18/$18` for `D+B`), breaking `V-1a`. Thus `IV-4a` climbs to `min_Y=66` with continuous high jumps and flips while keeping **`B = 0`**.

| Boss | Controllable Window | Ours `min_Y` (`@X, f`) | Frames `≤64` / `≤100` | Ours `B` Slashes / `A` Jumps | `4751M` `min_Y` / `B` |
|---|---|---:|---:|---:|---:|
| `I-2a` Barbarian | `2,554..3,001` (`448f`) | **`66`** (`@220, f=2,703`) | `0` / `346` | **`195`** / `36` | `66` / `113` |
| `II-3a` Bomberhead | `9,078..9,527` (`450f`) | **`32`** (`@241, f=9,273`) | `216` / `315` | **`188`** / `201` | `32` / `153` |
| `III-3a` Basaquer | `13,822..14,268` (`447f`) | **`82`** (`@219, f=13,987`) | `0` / `294` | **`170`** / `29` | `82` / `79` |
| `IV-4a` Kelbeross | `21,375..21,824` (`450f`) | **`66`** (`@219, f=21,550`) | `0` / `320` | `0`* / **`161`** | `102` / `0` |
| `V-4a` Bloody Malth | `29,312..29,761` (`450f`) | **`57`** (`@28, f=29,448`) | `28` / `75` | **`177`** / `31` | `160` / `119` |
| `VI-4a` Masked Devil | `37,337..37,785` (`449f`) | **`83`** (`@24, f=37,484`) | `0` / `344` | **`193`** / `33` | `82` / `122` |
| `VI-4b` Jaquio | `38,186..38,631` (`446f`) | **`85`** (`@25, f=38,238`) | `0` / `404` | **`213`** / `214` | `82` / `95` |

*\*`IV-4a` intentionally keeps `B = 0` to preserve `$0091/$0092 = $20/$20` Spin-Slash hitbox carry-over into `V-1a`.*

---

## Optimality Proofs & Future Work

1. **Global `$0062` Boss-Tally Optimality Theorem (`bank7:$F7E4..$F7F5`)**: The `game_time` subpixel prescaler `$0062` (period `61` ticks/sec) never resets between bosses. All 7 tallied bosses are at their theoretical minimum — notably, **`VI-4a` (`61–62` ticks) + `VI-4b` (`101–102` ticks) = `162–164 < 183`**, proving **`TM(VI-4a) + TM(VI-4b) ≥ 297` for every possible entry value `x0 ∈ [0..60]`** (`best_act6_4a5a.sol` achieves `149 + 148 = 297`).
2. **Act III–IV `-1f` Horizon**: Our post-Stage-24 audit found a `-1f` `III-2a` route (`EX=13,459`) that cleanly carries `-1f` through `IV-2a` Bird Stage to `IV-4a`, but costs `+3f` in `IV-4a`'s `$0062` boss tally (`150:03 → 150:02`). Recovering those 3 ticks without losing a frame in `II-2b` (`6,815`) or `III-2a` (`12,679..12,681` + `s6:03`/`s5:0b` RNG gate) remains the single cleanest target for a future `39,081f` run.
3. **`II-2c` Full `-2f` Unlock**: If an earlier Act I/II change shifts `II-2c` entry `$BF`/`$B5` by 1 frame, the `1f L+Start` pause in `II-2c` becomes unnecessary, unlocking `-2f` in Act II.

---

## Acknowledgements

- **eien86 & Scumtron** — authors of the previous record [4751M](https://tasvideos.org/4751M) / [7532S](https://tasvideos.org/7532S), including Scumtron's `NG1_BirdSim` analysis.
- **Ninja Gaiden TAS & speedrun community** — authors of [3223M](https://tasvideos.org/3223M) and earlier benchmarks, Bumbledon, Joecurr, blacksquall, Arcus, and TheRetroRunner.
- **JaffarPlus / BizHawk / NesHawk** — tooling that enabled cycle-accurate C++ search and exact oracle verification.

---

## Suggested Thumbnails

- `18679` — `IV-2a` Bird Stage exit (`-1f` lead preserved)
- `29311` — `V-4a` Bloody Malth lethal blow (`-2f` entering Act VI)
- `38185` — `VI-4b` Jaquio lethal blow (`-2f` ahead of `4751M`)
- `39081` — `VI-5a` Demon/Jashin final lethal blow (`16/16` HP, `0` Act VI DPCM, **`39,082f` WR**)
