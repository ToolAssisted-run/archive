A few new uses and exploitations of the Up+B variant of bad-access actions I had discovered back then but only used to a certain degree.

# Prince of Persia (NES) "any%" in 15:16.22 (55,064 frames)

- **Game:** *Prince of Persia* (USA, NES) — `NES-UNROM-09` (`UxROM`, 128 KB PRG, 8 KB CHR-RAM, no cartridge battery/WRAM)
- **Emulator & Core:** BizHawk 2.11.1 (`NesHawk` core, NTSC `3579546/59561` = `60.0988` fps, default `NES-UNROM-09` board settings, single standard NES controller, power-on start)
- **Movie file:** `PHASE3_TRACK_A_WR_230f.bk2` — `55,064` frames (`15:16.224`) from power-on to last input (frame `55,063`)
- **Chimera project:** `PrinceOfPersia-NES-55064.chimeraProject` (verified 0-byte state diff from power-on through frame 55,064 on Chimera `nightly-2026-12-28` `fec4a8cf` with `QuickerNesHawk` `nightly-2026-12-17` `ceabff96`)
- **Improves:** `[4651M]` by `eien86` (`15:20.051`, `55,294` frames, BizHawk 2.7.0 `NesHawk`, replaying identically on BizHawk 2.11.1 `NesHawk`) by **`230` frames (`3.827` seconds)** — `0` frames of emulator difference
- **Goals / Tags:** Aims for fastest time (Any%), uses major/minor game glitches, single player, default settings

## Companion Canonical Ending Variant

Alongside the primary `55,064`-frame Any% movie (strictly fastest to last input), a companion canonical variant (`PHASE3_TRACK_A_CANON_226f.bk2`, `55,068` frames / `15:16.291`) is also archived:

| Variant | Last Input Frame | Movie Length | vs `[4651M]` (Last Input) | Princess Room Entry | Princess Hug Frame | vs `[4651M]` (Princess Hug) |
|---|---:|---:|---:|---:|---:|---:|
| `[4651M]` (reference) | `55,293` | `55,294` | `0f` | `55,362` | `55,508` | `0f` |
| **`PHASE3_TRACK_A_WR_230f.bk2` (Primary)** | **`55,063`** | **`55,064`** | **`+230f` (`3.827 s`)** | **`55,160`** | **`55,306`** | **`+202f` (`3.361 s`)** |
| `PHASE3_TRACK_A_CANON_226f.bk2` (Companion) | `55,067` | `55,068` | `+226f` (`3.760 s`) | `55,136` | `55,282` | `+226f` (`3.760 s`) |

Both movies are identical through Level 13 and differ only in Level 14's final running alignment: the primary movie finishes input 4 frames earlier, while the companion variant enters the Princess room and triggers the reunion 24 frames earlier.

## Overview & Methodology

This improvement builds on `[4651M]` (the previous `NesHawk` Any% record by `eien86`) using a timing-accurate C++ re-implementation of the game's simulation calibrated frame-for-frame against `NesHawk`, paired with JaffarPlus and multi-room combat beam search.

Every stage was explored systematically against `[4651M]`'s timeline as a baseline, tracking sword-duel spacing, guard reaction RNG seeds, switch triggers, and level-transition timing. Because *Prince of Persia* (NES) carries guard AI RNG and animation sub-phases across rooms and levels, four levels intentionally trade 1–4 frames to carry a much faster combat seed into subsequent levels (`9` stages faster than `[4651M]`, `2` ties, `4` strategic multi-level trades).

## Key Improvements & Techniques

- **Level 1 Return-Trip Top-Row Warp (`+161` frames entering Level 2):** Through collecting the sword in Room 14 and returning to Room 6 (frame `4,004`), both runs match `[4651M]`. On the top row of Room 6, pressing an extended simultaneous button combination triggers an off-table player action that warps the Prince directly across Room 7 to the upper right exit — entering Room 5 **`212` frames ahead** of `[4651M]`. After descending through Room 5 into Room 1 (`+148f` net) and defeating the Room 2 guard 8 frames faster, the run enters Level 2 **`161` frames ahead**.
- **Level 7 No-Hit Room 1 Duel & Early Room 6 Floor Drop (`+22` frames):** Tighter sword-combat timing defeats the Room 1 guard **38 frames faster** without taking damage (`4 HP` kept vs `3 HP` in `[4651M]`), entering Room 6 34 frames early and catching an earlier `Up+Down+B` floor-drop window to exit Room 6 and enter Level 8 **`22` frames ahead**.
- **Levels 8–11 Multi-Seed Guard Chain (`+10` frames net, highlighted by `+19` frames in Level 9):** Rather than spending frames resetting the guard-AI seed in Level 8 (`-4f` trade across four guards), carrying the active seed directly into Level 9 unlocks a **`+24`-frame gain** through Room 12's guard and **`+5` more frames** on Room 16's guard (`+19f` net entering Level 10). Levels 10 and 11 bridge four more guards (`-5f` combined, including defeating Level 10 Room 4's guard on the first pass and cleanly stepping on Room 7's top-row exit switch before dropping down the shaft) to deliver the lead into Level 12.
- **Level 12 Guard & Earliest Level 13 Transition (`+11` frames):** An 11-frame faster Room 14 guard defeat followed by alternating `A`-button taps across the Level 12→13 transition catches the earliest rising edge on Level 13's title screen.
- **Level 13 Grand Vizier Jaffar Boss Fight (`+16` frames):** Re-optimized sword spacing and counter-attack timing against Jaffar in Room 0 cuts 16 frames from the boss duel and exits Room 0 28 frames earlier to enter Level 14 **`16` frames ahead**.
- **Level 14 Final-Input Alignment (`+4` frames):** Tighter final room running alignment enters Room 0 4 frames earlier and ends required input at frame `55,063` (`55,064` frames total, **`+230` frames / `3.827` seconds** ahead of `[4651M]`), after which the Prince automatically enters the Princess's chamber (`frame 55,160`), embraces the Princess (`frame 55,306`), and triggers the `"..PRINCE OF PERSIA.."` victory scroll (`frame 55,546`) with no further input.

## Stage by Stage

Each stage runs from its first visible active gameplay frame to the next stage's first visible active gameplay frame (including room play, exit animation, and level transition); Level 14 runs from its first visible gameplay frame to the movie's final input. The comparison movie syncs at these exact boundaries.

| Stage | 4651M end | New end | 4651M len | New len | Gain | Total | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| Intro | 812 | 812 | 812 | 812 | +0 | +0 | Title screen and intro cutscene: exact tie with 4651M |
| Level 1 | 5,843 | 5,682 | 5,031 | 4,870 | +161 | +161 | Return-trip top-row special action warp from Room 6 to Room 7 (+212f in Rm 7) + faster Room 2 guard (+161f net) |
| Level 2 | 10,639 | 10,479 | 4,796 | 4,797 | -1 | +160 | Global-timer and guard-seed alignment across four guards (-1f trade) |
| Level 3 | 15,631 | 15,469 | 4,992 | 4,990 | +2 | +162 | Skeleton and chasm route with tighter Room 5 exit alignment (+2f) |
| Level 4 | 19,820 | 19,658 | 4,189 | 4,189 | +0 | +162 | Mirror palace rooms: ties 4651M frame-for-frame (0f) |
| Level 5 | 24,751 | 24,587 | 4,931 | 4,929 | +2 | +164 | Faster Room 8 guard kill carried cleanly through the level (+2f) |
| Level 6 | 26,046 | 25,879 | 1,295 | 1,292 | +3 | +167 | Faster Room 5 guard kill and exit alignment (+3f) |
| Level 7 | 28,410 | 28,221 | 2,364 | 2,342 | +22 | +189 | 38f faster no-hit Room 1 guard kill (4 HP kept vs 3 HP) catches earlier Room 6 Up+Down+B floor drop (+22f) |
| Level 8 | 34,987 | 34,802 | 6,577 | 6,581 | -4 | +185 | Four-guard palace bridge carrying faster RNG seed into Level 9 (-4f strategic trade) |
| Level 9 | 41,251 | 41,047 | 6,264 | 6,245 | +19 | +204 | Three-guard combat breakthrough in Rooms 12 (+24f) and 16 (+5f) unlocked by carried seed (+19f net) |
| Level 10 | 43,536 | 43,334 | 2,285 | 2,287 | -2 | +202 | Two-guard palace bridge (early Room 4 kill + Room 7 top-row floor switch before shaft drop, -2f trade) |
| Level 11 | 47,346 | 47,147 | 3,810 | 3,813 | -3 | +199 | Two-guard palace bridge maintaining seed alignment into Level 12 (-3f trade) |
| Level 12 | 52,806 | 52,596 | 5,460 | 5,449 | +11 | +210 | 11f faster Room 14 guard defeat + earliest alternating A-tap on L12->L13 transition (+11f) |
| Level 13 | 54,540 | 54,314 | 1,734 | 1,718 | +16 | +226 | 16f faster Grand Vizier Jaffar boss duel in Room 0 and Room 2 exit door (+16f) |
| Level 14 | 55,294 | 55,064 | 754 | 750 | +4 | +230 | Final-input alignment before Princess room; last input at frame 55,063 (+4f; +230f total) |

## Verification

- **Genuine BizHawk 2.11.1 `NesHawk` Replay:** Both `PHASE3_TRACK_A_WR_230f.bk2` (`55,064` frames) and `PHASE3_TRACK_A_CANON_226f.bk2` (`55,068` frames) were extracted round-trip from their `.bk2` archives and replayed from power-on on genuine BizHawk 2.11.1 `NesHawk` (`NES-UNROM-09`, `WramSize = 0`, 0 pokes) with `0`-byte state differences against our verified reference traces through the Princess reunion and victory scroll.
- **Strict Last-Input Necessity:** Removing the final input frame (`55,063`) alters the Level 14 outcome and prevents reaching the same completion, confirming the movie ends strictly on its last needed input.
- **Reference Parity:** `[4651M]` (`55,294` frames) was replayed on the exact same BizHawk 2.11.1 `NesHawk` build through its Princess reunion (`frame 55,508`), confirming exact `0`-frame core parity between old and new captures.

## Credits & Thanks

- Jordan Mechner and Virgin Games for *Prince of Persia* (NES).
- `eien86` (`[4651M]`) and `Challenger` (`[4158M]`) for foundational routing, glitches, and previous records.
- Alyosha and FractalFusion for emulator accuracy auditing and comparison tooling inspiration.
- The BizHawk (`NesHawk`) and JaffarPlus communities.

[4651M]: https://tasvideos.org/4651M
[4158M]: https://tasvideos.org/4158M
