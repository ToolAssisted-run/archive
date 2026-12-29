From power-on to the game's ending by a wrong warp, with two players, in **6,416 input frames (1:46.758)**, counted on BizHawk 2.11.1 (NesHawk) and timed to the last input. "- END -" is complete on frame 6,552.

This improves our own [M100279](https://toolassisted.run/runs/M100279/) (6,508 frames) by **92 frames (1.53 s)**. This is a glitch run, in a category apart from normal play: the players visit only the first stage and never meet Fat Cat. Our run that plays the game through takes [30,838 frames](https://youtu.be/GjgY-UiGYic).

**What changed since 6,508:** Chip drops his spare life in the opening room while Dale brings one spare life on one heart to the boss; Dale dies at once so his respawn balloon floats over the right fist, letting both needed boss-shot bytes land on the second volley instead of waiting through four (Game Over 86 frames sooner). A tighter crate setup, second walk, and trigger pose open Zipper's box 92 frames sooner (frame 5,110) and hit the shot 92 frames sooner (frame 5,595).

**The flaw:** the ending has the wrong music. The song that starts when Zipper's box opens plays on, and the ending's own song never starts. The text and the pictures are the game's own, and no page is missing.

## How it works
- **The crash.** A player can hide under a wooden crate. If he throws it up (B and Up) while he is still under it, the game reads past the end of a table and runs its list of objects, at $0583 in memory, as code. The rest of the run arranges that memory so that the code leads to the ending.
- **The boss's shots** leave the two bytes that skip to the next useful part of the list. Here both bytes come from the second volley while Dale floats in his respawn balloon, and both players then lose their remaining lives. Game Over and Continue keep the bytes and lead back to the start of the stage.
- **Three crates** on the second visit are thrown so that each disappears at an exact place. The low bytes of their positions, `4C C6 C7`, are a jump to the code that starts a stage.
- **Three objects** higher up have to be in the right places of the list: their numbers, `20 1C 1B`, are a call.
- **Zipper** has to fly past one exact point. His place on the screen and Chip's press of Down are read as a jump to the crates' positions.
- **The shot, frame 5,595:** Dale throws from under a fourth crate as Chip presses Down. The positions of the two players and of that crate turn the stage number into 10, and stage 10 plays the ending.
- Seven presses of A turn its pages. The last one is on frame 6,416.

| Part | Ends on frame |
|---|---|
| Stage, first visit, to the boss | 3,245 |
| Boss, to Game Over | 3,731 |
| Continue | 3,997 |
| Stage, second visit, to the shot | 5,595 |
| Last press of A | 6,416 |
| "- END -" complete | 6,552 |

6,416 isn't proved to be the least.

## Comparison
- **Our earlier run ([M100279](https://toolassisted.run/runs/M100279/)):** 6,508 input frames (1:48.288), improved here by 92 frames (1.53 s).
- **Dugongue's [two-player wrong warp](https://youtu.be/Ceq6EYC48nA)** (December 25, 2026): we don't have its movie file, so this is measured from the video: the title appears on the same frame in both, and the ending and its last page turn come 1,011 frames (16.8 s) later than here. That puts its last press at about frame 7,427.

## Checks
- Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to 600 frames past "- END -".
- "- END -" answers the buttons as it does after normal play (checked against normal play on our emulator Subframe and with A on controller 1 in BizHawk).
- Left and Right, or Up and Down, are never pressed together.
- The encode was drawn by Subframe from the same movie and checked against BizHawk.

## Thanks
**Dugongue**, for the route. We had found the crash on December 22 but no way from it to the ending. Watching his video frame by frame showed us one: Game Over at the first boss, Continue, and the setup with a crate and Zipper on the wires of the same stage. We worked out the bytes in memory and how to place them ourselves, and whether his are the same we don't know. All inputs here are ours, from power-on.
