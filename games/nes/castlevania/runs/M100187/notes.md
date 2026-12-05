Once again the holy trinity: Human + AI + Bot saves the day.

Required reading: [Open letter to Sharkface](https://x.com/toolAssistedRun/status/2125644690565243126)

This movie is an improvement over the astonishingly-good-but-soon-to-be-rejected-anyway movie from sharkface ([10835S]) who came up with an amazing warp idea by accumulating enemies and going over the maximum pre-NMI cycles, thus modifying the level id and immediately dying, warping from stage7 to stage13. 

What I did here is use an AI to find suboptimal parts and [jaffarPlus](https://github.com/ToolAssisted-run/jaffarPlus) to refine them.

The new Castlevania "warps" movie is now a tA.r exclusive!

This movie was made with Chimera, but syncs with Bizhawk 2.11.1 (NESHawk) too.

AI Notes:

# Castlevania (NES) "warps" in 7:00.873 (25,294 frames)

- **Authors:** eien86, sharkface, Challenger.
- **Emulator:** quickerNesHawk (the C++ port of BizHawk's NesHawk core, commit 096d94f), one standard controller,
  from power-on. ROM: `Castlevania (U) (PRG0) [!].nes`.
- **Movie file:** `castlevania-warps-25294.chimeraProject`, for Chimera with the QuickerNesHawk core package
  3d4f1038. It holds the 25,294 controller rows and nothing else: the movie is input only.
- **Length:** 25,294 frames from power-on to the last input, 7:00.873 at 60.0988 frames a second. The game then
  finishes by itself: Dracula's second form dies 79 frames after the last input (frame 25,372), Simon takes the orb
  on 25,570 and the ending begins on 26,605.
- **Improves [10835S]** (sharkface & Challenger, 7:01.972, 25,360 frames; in judging) by **66 frames (1.098
  seconds)**.
- **Category:** "warps", as 10835S: the stage skip out of stage 7 is used. The warpless movie is [4840M]
  (Challenger & eien86, 10:12.13, 36,788 frames; submission 7636S), a different category that this movie leaves
  as it is.
- **Goals:** fastest time to the last input; uses the stage skip and the scroll glitch; takes damage to save time;
  the skip's arrival costs a life (as in 10835S).

## What we did

- **Tools.** The game was disassembled completely (every routine and every RAM byte named) and rebuilt as an exact
  C++ core, identical to quickerNesHawk instruction by instruction, with every routine also written as readable
  C++. The searches ran with JaffarPlus on that core, and for the last stage also on the game's logic alone, which
  is several times faster. Every result was replayed on the exact core and on stock quickerNesHawk before it was
  kept.
- **Stages 1 to 5 are 4840M's input, unchanged** (Challenger & eien86): the first 9,947 frames of this movie, of
  10835S and of 4840M are the same. We searched these rooms again, and the Phantom Bat's fight whole, and found
  no frame that survives to the next room. The game's random byte is CPU timing, so a room's gain has to leave
  the next room's first frame unchanged or be paid for there.
- **Medusa (stage 6): 8 frames.** A critical hit needs Simon touched on the whip's strike frame, and what touches
  him does not have to be the boss. Medusa drops a snake as she wakes, and the snake crawls faster than she flies.
  With the floor raised under it by the scroll glitch (three columns instead of two) the snake reaches Simon at
  his height and is the touch, three frames sooner. With the snake as the toucher, a hit on Medusa before the
  touch costs nothing: her 8 frames of standing delay only her. So she is hit four times as she wakes, by the
  whip once and by three boomerangs thrown ahead of time so that they pass through her then; the hearts are the
  boss screen's big heart. She has 48 of her 64 points at the touch and is dead on frame 10,489 (4840M and 10835S:
  10,497). Stage 7's play begins on frame 11,822 instead of 11,830.
- **Stage 7 and the skip: 14 frames.** 10835S's stage number changes from 7 to 13 on frame 13,208; this movie's on
  frame 13,186. _[How the skip works and how it was made 14 frames faster: to be written by its authors.]_ In both
  movies the arrival is still stage 7's room under the new number; Simon dies there and the game restarts in stage
  13, one frame later in this movie than in 10835S (168 frames against 167). Stage 13's play begins on frame
  13,354, 21 frames before 10835S's 13,375.
- **Stages 13 to 17: 44 frames.** Each stage was searched whole with JaffarPlus, and every press of the movie was
  moved, dropped or cut in a sweep of 196,130 single edits.
  - *Stage 13* ties 10835S. Faster ways to its door exist, but none carries the hearts, sub-weapon, whip and shot
    the next stages need.
  - *Stage 14: 43 frames.* 10835S stands and walks on the closing stair before the next room; this movie cuts 43
    of those frames. The shorter way changes the item drops after it, and the line was chosen among 6,046 ways of
    walking, standing, pressing a direction, attacking or pausing there so that Simon still reaches stage 15 with
    the axe and four hearts. Room 15-1 was then re-timed by its controller reads: 10835S has a lag frame there
    that this movie does not.
  - *Stage 15: 1 frame.* An axe thrown in a jump uses a spare heart; Death dies 1,573 frames after the stage's
    start, two frames sooner than in 10835S, and the orb is taken 153 frames later, as in 10835S. The clock then
    holds one more time unit (426 against 425), and the stage clear counts it off at a frame a unit: one of the
    two frames is given back.
  - *Stages 16 and 17* tie 10835S. Two presses (on the bridge and in the clock tower) are a frame later so that the
    drops come out as before: Simon enters stage 17 with 64 hit points, 12 hearts and the stopwatch, and stage 18
    with 32 hit points, 12 hearts, the chain whip and the boomerang.
- **Dracula (stage 18): 1 frame.** The stage is 10835S's own input for its first 1,890 frames: the screen locks on
  the same frame, the first form dies 672 frames later, and Simon takes his one survivable hit in the second form.
  Ten rows after that differ.
  - *The finish.* Simon drops the movie's third stationary throw and jumps backward while still facing the
    monster, so that he travels toward the orb's place and throws to the left. His last boomerang crosses the
    fireballs at the monster's mouth; destroying a fireball lets the boomerang strike the head again, and on its
    way back from the wall it strikes once more. The last input, Up+B on frame 25,293, leaves Dracula 10 points:
    the boomerang before it takes two (25,307) and the last one eight (25,341, 25,350, 25,351 and 25,372). Simon
    lands under the orb with a heart left. The kill is 11 frames later than with 10835S's finish, and the last
    input one frame sooner, which is what is timed.
  - *Searched after.* The stage was searched again around this line on the exact core and on the game's logic
    alone: the first form whole (with this line kept and without it: 27.8 million states a step), the second form
    whole (57.6 million states a step), and the last hundred frames before the last input (65 million states a
    step). Every run ended on this movie's last input. A setup that would end the first form 15 to 18 frames sooner
    by counting was tried by hand on the exact core and comes up short of hits.

## Stage by stage

Each row runs from a stage's first frame of play to the next one's. "Ends" counts frames from power-on. Stage 7
ends on the frame the stage number changes, and the last row ends on each movie's last input. Stage numbers are
the game's own (the status bar's). The comparison video syncs at the same points, so its numbers are these; it
shows each stage's start five frames later, when its picture is complete, which changes no gain.

| Stretch | 10835S ends | New ends | 10835S length | New length | Gain | Total | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| Title and intro | 578 | 578 | 578 | 578 | +0 | +0 |  |
| Stage 1, the courtyard | 1,363 | 1,363 | 785 | 785 | +0 | +0 |  |
| Stage 1, the castle | 3,378 | 3,378 | 2,015 | 2,015 | +0 | +0 |  |
| Stage 2 | 4,305 | 4,305 | 927 | 927 | +0 | +0 |  |
| Stage 3 | 6,328 | 6,328 | 2,023 | 2,023 | +0 | +0 |  |
| Stage 4 | 7,724 | 7,724 | 1,396 | 1,396 | +0 | +0 |  |
| Stage 5 | 9,375 | 9,375 | 1,651 | 1,651 | +0 | +0 |  |
| Stage 6 | 11,830 | 11,822 | 2,455 | 2,447 | +8 | +8 | Medusa hurt four times before her snake touches Simon |
| Stage 7 | 13,208 | 13,186 | 1,378 | 1,364 | +14 | +22 | the skip 14 frames sooner |
| After the skip | 13,375 | 13,354 | 167 | 168 | -1 | +21 | the arrival, a death and the restart in stage 13 |
| Stage 13 | 15,430 | 15,409 | 2,055 | 2,055 | +0 | +21 |  |
| Stage 14 | 17,551 | 17,487 | 2,121 | 2,078 | +43 | +64 | 43 rows of walking and standing on the closing stair cut |
| Stage 15 | 20,623 | 20,558 | 3,072 | 3,071 | +1 | +65 | an axe thrown in a jump: Death dead 2 frames sooner, 1 more frame of tally |
| Stage 16 | 22,268 | 22,203 | 1,645 | 1,645 | +0 | +65 |  |
| Stage 17 | 23,375 | 23,310 | 1,107 | 1,107 | +0 | +65 |  |
| Stage 18 | 25,360 | 25,294 | 1,985 | 1,984 | +1 | +66 | the last boomerang a frame sooner, through Dracula's fireballs |

## Verification

- **Stock quickerNesHawk** (096d94f) plays the 25,294 rows from power-on, then released rows: Dracula dies on
  25,372, the orb is taken on 25,570, the ending runs from 26,605 to 30,646 and the second quest is playable on
  30,675. The encode was captured from this replay, its RAM equal to the replay's after every one of its 30,700
  frames. Our exact core gives the same RAM after every one of them as well.
- **BizHawk 2.11.1** (its NesHawk core run headless with default sync settings): the same frames for the kill, the
  orb, the ending and the second quest, and the RAM equal to stock quickerNesHawk's after every frame from 759 to
  30,658. Frames 562 to 758 differ (part of the collision map that the courtyard's first drawing fills
  differently, the draw queue, stack and random-byte leftovers): that stretch is 4840M's own input, and 4840M
  shows exactly the same 197 frames on BizHawk 2.11.1. It is a difference between NesHawk and quickerNesHawk, with
  no effect on the play. The second quest's courtyard differs the same way from 30,659 on.
- **Chimera** (nightly ddbf0a32 with the package 3d4f1038) plays the project with the RAM equal to stock
  quickerNesHawk's at the last input, and, with released rows added, at the second quest's first frame of play.
- 10835S replays on stock quickerNesHawk to its last input (25,360 frames). The comparison video was captured
  from that replay and this movie's.

[10835S]: https://tasvideos.org/10835S
[4840M]: https://tasvideos.org/4840M
