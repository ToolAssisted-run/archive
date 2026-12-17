# Prince of Persia (Apple II) "any%" in 18:03.78 (64943 frames)

## Overview & Timing

- **Movie length (TASVideos timing):** `18:03.78` (`64943` driver frames at `1640625/27379` = `59.922751` Hz, power-on through `YouWin` at frame `64942`)
- **In-game timer (run objective):** `7461` game frames (`FrameCount`), or `10:17.46` IGT (`SPECIALK.S`: `min = 725` frames/minute; timer freezes upon killing Jaffar on Level 13 and remains stopped on Level 14)
- **Total gameplay search steps (Levels 1-14):** `7705` (`FrameCount` advances on Levels 1-12 and Level 13 until Jaffar dies, plus the non-ticking stairs/Level 14 steps)
- **Category / Goals:** Any% (beaten as fast as possible on the in-game timer; real-time tiebroken by CPU cycles; warps/wall-clips/gate-clips used; one-shot Jaffar entertainment choice on Level 13)
- **Prior TASVideos publication:** None (first Apple II *Prince of Persia* submission; routed against DOS `5206M` segments re-searched on QuickerSDLPoP as a baseline)

## Emulator, Core & Movie File

- **Emulator:** Chimera `Nightly 2026-12-16` (`3e59c120`)
- **Core:** `AppleWin` (`chimera-core-applewin` `Nightly 2026-12-11`, commit `d9a829e9413af9fb43e9826c7a51d32c29145440`, package SHA-1 `5DFCC06A2B34FC0E2E6EB089F82B53C5F0CF629F`; search & oracle built against `bef8a3a`, identical determinism confirmed byte-for-byte)
- **Settings:** Default (`model=apple2eEnhanced`, `video=colorTv`, `refreshRate=60`, `joystick1=true`, `mockingboard=slot4`, `enhanceDiskSpeed=true`, `memoryPattern=ffff0000`, `randomSeed=1`)
- **Input:** Apple II Joystick 1 (`X`/`Y` axes + `Button 1`) + keyboard (`Ctrl-G`/`Ctrl-R`/`Ctrl-L` on Level 3, `Return` past title/menu, `Open Apple` on princess cutscenes, `Next Disk 1` swap)
- **Disk images (SHA-1):**
  - `floppy1`: `pop-disk1.dsk` (`6EA6422FE7942405F192218E902052DA5FAAB0B5`)
  - `floppy1`: `pop-disk2.dsk` (`BD500EA980B674C281B5FE90517BC4D80F8F252E`)
  - `floppy2`: `pop-disk3.dsk` (`F4393B86A1DBC4B967DF1DE590EFAC5A533029EE`)
- **Project file:** `PrinceOfPersia-AppleII.chimeraProject` (zero ROM/disk bytes inside)

## Methodology & Verification

1. **Source-aligned fast core (`quickerPoPA2`):** Built directly from Jordan Mechner's public 6502 assembly source (`jmechner/Prince-of-Persia-Apple-II`) combined with exact AppleWin CPU/video/disk oracle captures (`popa2-oracle`), searched with **JaffarPlus** (384 threads on `jaffanator02`).
2. **Machine = Logic check (`popa2-logiccheck`):** Every accepted level was replayed with `--changecap 128` verifying `0` input conflicts, `0` end mismatches, and `0` live-byte divergences against the full 6502 machine core.
3. **Oracle = Core cycle lockstep:** Every level transition and cutscene press was verified against `popa2-oracle` hitting every `MainLoop` (`0x218C`), `LoadNextLevel` (`0x21C8`), `RESTART` (`0x20E2`), and `YouWin` (`0x250E`) on the exact CPU cycle.
4. **Full end-to-end Chimera nightly verification:** `PrinceOfPersia-AppleII.chimeraProject` (`64943` frames) replayed cleanly in `chimera-run` (`3e59c120` + `applewin d9a829e9`); full 64 KiB `Main RAM` and 64 KiB `Aux RAM` dumps after frame `64943` match `popa2-oracle` byte-for-byte (`65536 == 65536` on both banks).

## Stage-by-Stage Table

| Level | Driver Frames | Game Steps | Cumulative | DOS Benchmark | Diff (vs DOS+stairs) | Notes |
|---:|---:|---:|---:|---:|---:|---|
| 1 | `2372-4386` | 233 | 233 | 244 | -11 | Route matches DOS; avoids restart (Danger theme). |
| 2 | `5801-12118` | 940 | 1173 | 934 | -4 | Segments 0200-0204; free 1-HP drop onto exit ledge (-4 vs DOS + stairs). |
| 3 | `13592-17111` | 543 | 1716 | 1101 | -558 | Ctrl-G/R/L save-restore passes L7 copy protection; col-9 wall clip skips skeleton (-558 vs DOS). |
| 4 | `17627-21587` | 493 | 2209 | 575 | -92 | Back-first col-4 wall clip to exit plate and back; no mirror (-92 vs DOS + stairs). |
| 5 | `21700-26760` | 494 | 2703 | 486 | -2 | Back-in clip through Room 8 closed gate; exit takes Kid at frame 120 of 172 (-2 vs DOS + stairs). |
| 6 | `27267-28942` | 214 | 2917 | 217 | -13 | Loose floor falls on Room 11 opener; running jump through closing gate (-13 vs DOS + stairs). |
| 7 | `29222-32558` | 447 | 3364 | 496 | -59 | Copy protection passed (`yellowflag $80`); bypasses chomper upstairs, feather fall (-59 vs DOS + stairs). |
| 8 | `33580-35772` | 294 | 3658 | 742 | -458 | Double col-6 wall clip into Room 4 and onto exit floor; skips guard & mouse (-458 vs DOS + stairs). |
| 9 | `36565-44640` | 1177 | 4835 | 1359 | -192 | Room 12 gate clip + Room 3 wall clip + Room 2 sword-drawn back-step clip (-192 vs DOS + stairs). |
| 10 | `44885-47955` | 324 | 5159 | 481 | -167 | Double closed-gate clip (Room 5 + Room 8 via guard hit push) + wall-bump crouch cancel (-167 vs DOS + stairs). |
| 11 | `48049-54476` | 838 | 5997 | 818 | +10 | Room 2 `#gate` bump landing; Room 16 guard knocked onto row 1 for unopposed return (+10 vs DOS + stairs). |
| 12 | `54931-61017` | 1174 | 7171 | 897 | +277 (Apple II climbs full tower) | Direct `r15->r18` jump skipping Room 21; Shadow merge (`4/4` HP) + phantom bridge exit (`LoadNext1->RESTART`). |
| 13 | `61188-63970` | 404 | 7575 | 355 | +39 | Re-entry `s_Jaffar = 10` one-shot backstab kill (25-frame alert-free window; `373`-row pit-kill is 18 IGT faster). |
| 14 | `64176-64943` | 130 | 7705 | 127 | +3 | Clips closed gate `3[1][9]` (`BA1F=0`), hits `2[1][9]` opener, leaps into Room 5 (`YouWin 0x250E`). |
| **Total** | **`0-64942` (`64943`)** | **7705** | **7705** | — | — | **IGT: `7461` ticks (`10:17.46`)** |

## Key Apple II Mechanics & Techniques

- **Col-9 & Col-4 Wall Clips (Levels 3, 4, 8, 9):** Apple II predates DOS PoP's collision fixes. Turning or jumping against right-side walls (`col 9`) or Room 4/Room 3 walls (`col 4` / `col 6`) clips Kid horizontally through solid stone or drops through floors, skipping the Level 3 skeleton, Level 4 mirror, and the entire Level 8 guard + mouse sequence (`-458` frames on Level 8 alone).
- **Closed-Gate Clips (Levels 5, 9, 10, 14):** Clipping closed gates by turning (`Level 5`), sword-drawn back-stepping (`Level 9`), taking an enemy sword hit (`Level 10` Room 8), or room-border left movement (`Level 9` Room 12, `Level 14` Room 3).
- **Level 7 Copy-Protection Bypass:** This cracked disk fails the Level 7 potion copy protection unless `yellowflag` (`$80`) is set by saving/restoring. A `Ctrl-G` / `Ctrl-R` / `Ctrl-L` save-and-restore on Level 3 sets `$80` legitimately in `0` lost game steps (and manipulates the Level 3 seed cleanly).
- **Level 10 Room 8 Fall-Bump Difference vs DOS:** Confirmed in 6502 source (`CTRL.S:159` `cmp #4` at `$3A88` vs DOS `< 3`) that Apple II's edge pushback closes DOS's 1-pixel `#block` wall-bump window (`x=66`); instead Level 10 uses a `f=110` wall-bump crouch-cancel (`-9` frames). Conversely, `#gate` has `CMPSPACE=1` (no `hitflr` pushback), so Level 11 Room 2's gate-bump landing works (`-2` vs DOS).
- **Level 11 Guard Knockdown Route:** Instead of fighting Room 16's guard on the return trip, Kid knocks the guard off row 0 onto row 1 (`0` damage taken) for an unopposed run to the Level 11 exit (`-10` vs naive return).
- **Level 12 `HANG_ON_TELEPORT` Absence & Phantom Bridge:** Verified in 6502 source that `Cup` (`AUTO.S:1709`) preserves physical row `P` and `CHECKALERT` blocks remote Shadow merging, ruling out DOS's tower warp; instead Kid jumps directly `r15[2][2] -> r18[0][7]` skipping Room 21, merges with the Shadow (`4/4` HP), and exits across Room 2's phantom bridge.
- **Level 13 `s_Jaffar = 10` One-Shot Backstab (`404` rows):** Playing `s_Jaffar` synchronously clears `SongCue`, leaving at most a `25`-frame alert-free window (`SongCount = 25`). Kid dips `r1 -> r3` to respawn Jaffar unarmed (`CharSword = 0`) and re-cue `s_Jaffar`, run-jumps the loose floor, rolls behind Jaffar (`ag = 0`), draws and turns without `tap`, and deals `100` damage (`6 -> 0` HP) in one strike.

## Known Improvement / Entertainment Trade-Off

- **Level 13 Pit-Kill (`373` rows / `7443` IGT frames):** Luring Jaffar onto Room 1 loose floor `r1[0][2]` completes Level 13 in `373` rows (`-31` steps / `-18` IGT frames faster than the `404`-row one-shot). The `404`-row `s_Jaffar` one-shot kill was intentionally kept for entertainment value.

## Thanks

- **Jordan Mechner** for *Prince of Persia* and for releasing the original Apple II 6502 assembly source.
- **Sergio Martin (eien86)** for routing, Apple II clip discoveries, Chimera + AppleWin port, and TAS direction.
- **The AppleWin & JaffarPlus / Chimera contributors** for deterministic tooling and search infrastructure.
