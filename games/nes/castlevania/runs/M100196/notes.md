It was only a matter of time! Finally cracked it with Gemini Neon

# AI Summary
# Castlevania (NES) "warps" in 4:34.431 (16,493 frames)

- **Authors:** eien86, sharkface, Challenger.
- **Emulator:** BizHawk 2.11.1, NesHawk core (default sync settings, one standard controller, port 2 unplugged), from
  power-on; also verified on Chimera (`quickerneshawk`, core package `3d4f1038`). ROM:
  `Castlevania (U) (PRG0) [!].nes`.
- **Movie files:** `castlevania-warps-16493.chimeraProject` (Chimera / QuickerNesHawk `3d4f1038`) and
  `castlevania-warps-16493.bk2` (BizHawk 2.11.1 NesHawk). Each holds the 16,493 controller rows and nothing else:
  the movie is **100% inputs-only** from power-on (no external RAM pokes or aids).
- **Length:** 16,493 frames from power-on to the last input, **4:34.431** at `60.0988` frames a second (`3579546/59561`).
  The game then finishes by itself: Dracula's second form dies on frame 16,608, Simon takes the orb on 16,806, the
  ending runs through 21,710 (`THANK YOU FOR PLAYING.`), and the second quest is playable on 21,739.
- **Improves [10835S]** (sharkface & Challenger, `7:01.972`, 25,360 frames) by **8,867 frames (2:27.540)**, and improves
  our prior inputs-only Stage 13 warp movie (`castlevania-25294.sol`, `7:00.873`, 25,294 frames) by **8,801 frames
  (2:26.442)**.
- **Category:** "warps", as 10835S: uses the stage-skip glitch out of Stage 7. The warpless movie is [4840M]
  (Challenger & eien86, `10:12.13`, 36,788 frames), a separate category.
- **Goals:** fastest time to the last input; controller-only inputs from power-on; uses the Stage 7 skip and the
  scroll glitch; takes damage to save time; the skip's arrival costs a life to respawn in Stage 18.

## What we did

- **Tools.** The game was completely disassembled and rebuilt as an exact C++ core matching NesHawk / quickerNesHawk.
  Route searches ran on the exact core (and on the decompilation logic alone for Stage 18), and the complete movie
  was verified from power-on on both Chimera (`quickerneshawk` `3d4f1038`) and headless BizHawk 2.11.1 NesHawk.
- **Stages 1 to 4 (frames 0–7,724):** Unchanged from 4840M / 10835S.
- **Stages 5 and 6 (frames 7,724–13,009):** Picks up and preserves the **Stopwatch** sub-weapon through Stage 6 into
  Stage 7 (`-788` and `-391` frames vs 10835S's boomerang route), arriving at Stage 7 ready to manipulate the object
  and sprite setup cleanly.
- **Stage 7 direct skip to Stage 18 (frame 14,205):** Previously, inputs-only Stage 7 runs were capped at warping
  `7 → 13` (skipping Stages 8–12) because the sprite-table stream executed after a single bank-5 overrun increments the
  stage counter once (`+6`) before branching back out of bounds. Using the Stopwatch to build a dense multi-object
  screen, jumping to trigger a bank-5 overrun while placing the required sprite pair (`Y=$C1, T=$B4, X=$60`), and
  inserting a timed 134-frame pause (`frame 14,193` region) to rotate that pair into the sprite execution window causes
  the executed sprite stream to loop cleanly **twice** (`7 → 13 → 18`) and return via `RTS` (`$60`) on frame
  **14,205** with `nmi_busy = 0`. Simon dies in the resulting glitched room and respawns cleanly at the start of Stage
  18 on frame **14,462** (`+9,910` frames gained over 10835S's Stage 7→13 arrival plus Stages 13–17).
- **Dracula (Stage 18, frames 14,462–16,493):** Because the Stage 18 respawn resets Simon's inventory to 64 HP, 5
  hearts, the leather whip, and no sub-weapon, we play the full 64-HP wall-and-slab fight (`2,031` frames to the last
  input): collecting the boomerang, big heart, and whip upgrade while keeping column 0's raised slab via the scroll
  glitch, farming multipliers from Dracula's body and destroyed shots, spending one damage boost on Form 1 (`X=29`) and
  two on Form 2 (plus held `B` on `frame_counter & 15 == 0` to call Form 2's leap early), and ending with a final
  Up+B boomerang throw on frame **16,492** whose passes and fireball re-arms finish Dracula on frame **16,608**.

## Stage by stage

Each row runs from a stage's first frame of play (`game_mode == 5, game_submode >= 6`) to the next one's. "Ends" counts
frames from power-on (`starts.py --md`). Stage 7 ends on the frame the stage number changes (`warp`), and the last row
ends on each movie's last non-empty input frame plus one. The comparison video syncs at the same points (showing each
stage's start 5 frames later once its picture has drawn, leaving every stretch gain and the total unchanged).

| Stretch | 10835S ends | New ends | 10835S length | New length | Gain | Total | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| Title and intro | 578 | 578 | 578 | 578 | +0 | +0 |  |
| Stage 1, the courtyard | 1,363 | 1,363 | 785 | 785 | +0 | +0 |  |
| Stage 1, the castle | 3,378 | 3,378 | 2,015 | 2,015 | +0 | +0 |  |
| Stage 2 | 4,305 | 4,305 | 927 | 927 | +0 | +0 |  |
| Stage 3 | 6,328 | 6,328 | 2,023 | 2,023 | +0 | +0 |  |
| Stage 4 | 7,724 | 7,724 | 1,396 | 1,396 | +0 | +0 |  |
| Stage 5 | 9,375 | 10,163 | 1,651 | 2,439 | -788 | -788 | picks up and keeps the Stopwatch |
| Stage 6 | 11,830 | 13,009 | 2,455 | 2,846 | -391 | -1,179 | enters Stage 7 with the Stopwatch |
| Stage 7 | 13,208 | 14,205 | 1,378 | 1,196 | +182 | -997 | inputs-only `7 -> 18` via Stopwatch sprite alignment + pause |
| After the skip | 23,375 | 14,462 | 10,167 | 257 | +9,910 | +8,913 | death/respawn directly into Stage 18 (skips Stages 13–17) |
| Stage 18 | 25,360 | 16,493 | 1,985 | 2,031 | -46 | +8,867 | 64-HP wall fight (`leather whip` + 3 damage boosts); last input `16,492` |

## Verification

- **BizHawk 2.11.1 NesHawk (headless oracle):** Plays the 16,493 rows (plus idle frames through 22,092) from power-on
  with 0 external pokes (`lag 89`): Stage 7 transitions directly to Stage 18 (`busy=0`) on frame **14,205**, Stage 18
  play starts on **14,462**, last input is **16,492**, Dracula dies on **16,608**, orb clear (`mode=12`) is on
  **16,806**, credits start (`mode=15`) on **17,669**, ending finishes on **21,710**, and Second Quest is playable on
  **21,739**. Both the encode (`castlevania-warps-16493.mp4`) and the comparison (`comparison-10835S.mp4`) were captured
  from this BizHawk 2.11.1 NesHawk replay, matching our exact-core RAM on every single frame from **759 to 21,722**
  (with only the known NesHawk vs quickerNesHawk courtyard first-draw differences in Stage 1-0 frames `562–758` and
  Second Quest courtyard `21,723–22,092`).
- **Chimera (`quickerneshawk`, package `3d4f1038`):** `castlevania-warps-16493.chimeraProject` plays from frame 0 with
  `status=OK` and **0 bytes** of RAM difference against the exact core at every checked milestone (`14,205`, `14,462`,
  `16,492`, `16,608`, `16,806`, `17,669`, and `21,739`).
- **10835S comparison baseline:** Captured from `M10835.sol` (25,360 frames) on BizHawk 2.11.1 NesHawk (`lag 102`).
