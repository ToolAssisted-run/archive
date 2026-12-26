Another TAS made by the holy trinity: human + AI + JaffarPlus

A single frame saved at the very last stage!

# Contra (Japan) 1-Player Any% TAS in 08:48.180 (31,743 Frames)

- **Authors:** eien86, Mars608 & aiqiyou
- **Category:** Any% (1 Player)
- **Emulator / Core:** BizHawk `2.11.1` — `NesHawk` (cycle-accurate `QuickerNesHawk` + VRC2b verification)
- **ROM:** `Contra (J).nes` (Mapper 23, Konami VRC2b, PCB `LROG009-00`, `128 KB` PRG / `128 KB` CHR)
  - Full ROM SHA-1: `376836361f404c815d404e1d5903d5d11f4eff0e` | MD5: `0e40bc1b049c16c5d7246cc28399cb5d`
  - Headerless SHA-1: `be9dd65be8db897978dd34533dd3a037784a8ee9` | MD5: `d306c54ccfdf5cb4f8ec588f19b3e33d` | CRC32: `B27B8CF4`
- **Frame Count:** `31,743` frames (last input on frame `31,742`, 0-indexed)
- **Time (NTSC `60.0988` Hz, `3579546/59561` fps):** `08:48.180` (`08:48.18`)
- **Previous Published Record (`4623M`, FCEUX `2.2.2`):** `31,745` frames (`08:48.213` / `08:48.21`)
- **Improvement:** **`-2` raw frames (`-0.033s`) / `-1` true gameplay frame (`Stage 8`)**
- **Lag Frames / Deaths / Final Lives:** `13` lag frames | `0` deaths | `8` lives at ending (weapon `0x13` = Rapid Spread)

---

## Movie Files & Checksums

| Artifact | Format | Frames | SHA-256 | MD5 |
|---|---|---:|---|---|
| `contra-31743.chimeraProject` | Chimera / JaffarPlus | `31,743` (`40` markers) | `0a3119666ce4d96381c5f9ac7f80697c1c0496e56eae71bc28eaff183ce562a0` | `6e3c48aab50dd1bc6331d4768f5f18e5` |
| `contra-31743.bk2` | BizHawk `2.11.1` (`NesHawk`, `VRC2_4`) | `31,743` | `c4efed817dc1ea25e6585aa7cb93642cf56f031dd719af4beaaaf92cc0325813` | `c4b59de628b274f1c28aa4b470641ce4` |

---

## Stage-by-Stage Comparison vs `4623M`

`4623M` was recorded on FCEUX `2.2.2`, which exhibits different NMI/DMC DMA alignment during boot and stage loads than cycle-accurate BizHawk `2.11.1` `NesHawk` (verified byte-exact against hardware timing). Specifically:
- `NesHawk` boots `1` frame earlier into Stage 1 control (`f=448` vs FCEUX `f=450`), giving a baseline `-1f` cumulative offset from Stage 1 onward.
- Stages 1–7 tie `4623M` frame-for-frame across every true gameplay segment (`+0f` stage deltas in Stages 2–7).
- Stage 8 (`Alien's Lair`) achieves **`2,999` frames** vs `4623M`'s **`3,000` frames**, gaining **`-1` true gameplay frame** for a **`-2` raw frame** total improvement.

| Stage | `4623M` Frames (`FCEUX`) | `4623M` Cumul End | Our WR Frames (`NesHawk`) | Our WR Cumul End | Stage Delta | Cumul Delta |
|---|---:|---:|---:|---:|---:|---:|
| Stage 1 · Jungle (incl. Boot) | `4,084` (`0..4083`) | `01:07.95` | `4,083` (`0..4082`) | `01:07.94` | `-1f` *(boot)* | `-1f` (`-0.02s`) |
| Stage 2 · Base 1 | `3,207` (`4084..7290`) | `02:01.30` | `3,207` (`4083..7289`) | `02:01.28` | `0f` | `-1f` (`-0.02s`) |
| Stage 3 · Waterfall | `3,116` (`7291..10406`) | `02:53.15` | `3,116` (`7290..10405`) | `02:53.13` | `0f` | `-1f` (`-0.02s`) |
| Stage 4 · Base 2 | `4,588` (`10407..14994`) | `04:09.49` | `4,588` (`10406..14993`) | `04:09.48` | `0f` | `-1f` (`-0.02s`) |
| Stage 5 · Snow Field | `5,806` (`14995..20800`) | `05:46.10` | `5,806` (`14994..20799`) | `05:46.08` | `0f` | `-1f` (`-0.02s`) |
| Stage 6 · Energy Zone | `3,783` (`20801..24583`) | `06:49.05` | `3,783` (`20800..24582`) | `06:49.03` | `0f` | `-1f` (`-0.02s`) |
| Stage 7 · Hangar | `4,161` (`24584..28744`) | `07:58.28` | `4,161` (`24583..28743`) | `07:58.27` | `0f` | `-1f` (`-0.02s`) |
| Stage 8 · Alien's Lair | `3,000` (`28745..31744`) | `08:48.21` | `2,999` (`28744..31742`) | `08:48.18` | **`-1f`** *(gameplay)* | **`-2f` (`-0.03s`)** |
| **Total** | **`31,745`** | **`08:48.213`** | **`31,743`** | **`08:48.180`** | **—** | **`-2f` (`-0.033s`)** |

---

## How Stage 8 Saves `-1` True Gameplay Frame

Exhaustive 6502 reverse-engineering of `Contra (J).nes` paired with targeted bullet-packing optimization in Stage 8 yields a clean `-1` frame gameplay improvement (`2,999f` vs `3,000f`) built from four concrete differences:

1. **Early Barrier `B` Pickup (`rel +461`):** On Stage 8 relative frame `461` (`f=29,205`, `ws=0143`), our run collects the Barrier (`B`) powerup (`inv=128`), `95` frames earlier than `4623M` (`rel=556`, `ws=01A0`). Full contact immunity lets Bill run through spawns unhindered and set up Alien Guardian `1` frame sooner (`ws=01B0` at `rel=571`, `f=29,315` vs `4623M`'s `rel=572`).
2. **Alien Guardian Defeated `3` Frames Earlier (`rel +757`):** Tight bullet packing drops Alien Guardian (`0x10`, `103` HP) to `HP=0` at `rel=757` (`f=29,501`) while `4623M` still has `HP=3` (dying at `rel=760`). As a result, the exit wall at `ws=01F2` clears `3` frames earlier (`rel=835`, `f=29,579` vs `4623M`'s `rel=838`, `f=29,583`).
3. **10 vs 11 Corridor Scroll Stalls (`rel +2,859`):** Across the `0x01F2..0x09D0` spider and mouth corridor, our run incurs only `10` scroll stalls vs `4623M`'s `11` (avoiding `4623M`'s `rel=2,811` jump stall), reaching scroll trigger `ws=0x09D0` and spawning Boss Heart (`0x16`, `103` HP) **`4` Stage 8 frames earlier** (`f=31,603` vs `4623M`'s `f=31,608`).
4. **Point-Blank `P_x=152` Boss Heart Kill (`rel +2,998`):** Entering boss scroll-lock at `ws=0x0A00` (`f=31,651`) and pressing flush to `P_x=152`, airborne Spread volleys spawn only `1` frame from the Heart's hitbox:
   - On **`rel=2,998` (`f=31,742`)**, `4623M` only holds `R` with Boss Heart `HP=5` and `1` active bullet; our run fires the final `U+R+B` Spread volley with Boss Heart `HP=4` and `4` live bullets in flight, **ending all controller input at `2,999` Stage 8 frames (`31,743` total)**.
   - On **`rel=2,999` (`f=31,744`)**, `4623M` must press `U+R+B` for one extra input frame while our run is already hands-off (`HP=3`, `3` bullets mid-air). Both reach `HP=0` at `rel=3,003` (`NEW f=31,747`, `OLD f=31,748`), confirming a true `-1` gameplay frame victory.

---

## Notable Technical Highlights (Stages 1–7)

- **Stage 1 (`Jungle`):** Optimal power-on `Start` timing (`f=6, 8, 394, 397`) enters `lr=04` `1` frame earlier than FCEUX (`f=448`), collects `M -> S -> R` (`0x13`), defeats the Wall Core in `83` frames (`f=3,621`), and walks `3` frames off the `y=164` ledge during `lr=09` auto-clear to hit Stage 2 Start at `f=4,083`.
- **Stage 2 (`Base 1`):** Clears Rooms 2–5 on optimal `271f`/`278f` hardware pacing (`f=6,467` Boss Room, `-4f` raw vs `4623M`), destroys all `4` Wall Platings in `46` frames (`f=6,646`), and uses `X=119..120` slot `0+1` alignment for a `31`-frame Boss Eye kill (`f=6,741`, `1f` above the `30f` hardware minimum).
- **Stage 3 (`Waterfall`):** Manipulates `ROCK3` (`t=0x10`) mod-4 spawn parity at `f=8,651` (`-3f`) to lock Gromaides scroll at `f=9,165`, then fires a `10/10` Ground Wave 1 volley onto Gromaides Mouth (`f=9,936`, `P=(129, 197)`, zero-walk clear tail).
- **Stage 4 (`Base 2`):** Matches exact `464f` hardware room floors in Rooms 6–7, applies a deterministic `SL`/`SR` (`Select`/`Right`) peel in Room 8 to split multi-HP cores into `10` singles (`E_boss = f=14,179`), clears Boss Shields at `f=14,339`, and packs airborne Spread rays onto Gemini for `BOSS_DEFEATED=1` at `f=14,445`.
- **Stage 5 (`Snow Field`):** Matches `480f` floors on both Tanks and executes a 2-generation reverse-slot (`15 -> 0`) Spread pack on `0E@11:B0` (`10` consecutive hits at `f=19,627`) to cancel an enemy spawn, offsetting `NesHawk`'s `+1f` Stage 5 load lag and clearing Boss UFO on its `58f` hardware floor (`f=20,371`).
- **Stage 6 (`Energy Zone`):** Uses two `2`-frame `Start` pauses (`f=22,474`, `f=22,505`) to shift `FRAME_COUNTER & $7F` cleanly past Tower 2's `$40/$60` flame checks, then fires three opposing D-pad `L+R+B` air shots (`f=24,213`, `24,217`, `24,221`) to drift left while aiming right during Gordea's `117f` kill (`f=24,238`).
- **Stage 7 (`Hangar`):** Hits exact `+18/+20/+20/+20` moving cart boosts and `17f`/`3f` obstacle clearances, then carries `$03A8` (`PLAYER_BULLET_X_VEL_ACCUM`) subpixel fractions across waves to kill the Armored Door in `69` frames (`HP=0` at `f=28,301`, `BOSS_DEFEATED=1` at `f=28,303`).

---

## Methodology & Verification

1. **Byte-Exact Disassembly & Private C++ Core:** Full `ca65`/`ld65` byte-exact disassembly of `Contra (J).nes` (`262,160` B, `0` uncovered runtime RAM) paired with a custom `QuickerNesHawk`-exact C++ core (`contraCore.hpp` + VRC2b Mapper 23) lockstep-verified with `0` byte/cycle diffs against genuine BizHawk `2.11.1` `NesHawk`.
2. **State-Space Search (`JaffarPlus`):** 256-core search on `jaffanator01` with exact target-centric bullet impact hashing (`ImpactCompact` / `ImpactMask8`), `$03A8` subpixel tracking, and physics-derived input pruning (opposing D-pad `L+R`/`U+D` allowed per TASVideos standard rules).
3. **Quad-Engine Verification:** Replayed all `31,743` frames across `build/contrarun`, `bin/nhram`, BizHawk `2.11.1` `nesHawkOracle`, and `bin/jaffar-player-contra` with **`0`-byte RAM difference** across all engines (`13` lag frames, full RAM trace SHA-256 `91c422c285763861689474ab153dbc7ebb07328ac0616259c2cd74ffa7a43358`, JaffarPlus final state hash `0x60BA85CE2142CC7C7E50EC49B7EB6CA2`).
4. **Clean Ending / No-Softlock Check:** Post-input playback through `f=39,367` (`32,542..39,367` blank tail, SHA-256 `2642b2c37327e478f22d06996958b283706d549c17fb0eec22746d6c51ab2804`) completes the full rescue helicopter cutscene, staff roll, and clean black fade (`f=39,365`) immediately prior to Loop 2.
