From power-on to the game's ending by a wrong warp, with two players, in **6,508 input frames (1:48.288)**, counted on BizHawk 2.11.1 (NesHawk) and timed to the last input. "- END -" is complete on frame 6,644.

This is a glitch run, in a category apart from normal play: the players visit only the first stage and never meet Fat Cat. Our run that plays the game through takes [30,838 frames](https://youtu.be/GjgY-UiGYic).

**The flaw:** the ending has the wrong music. The song that starts when Zipper's box opens plays on, and the ending's own song never starts. The text and the pictures are the game's own, and no page is missing.

## How it works
- **The crash.** A player can hide under a wooden crate. If he throws it up (B and Up) while he is still under it, the game reads past the end of a table and runs its list of objects, at $0583 in memory, as code. The rest of the run arranges that memory so that the code leads to the ending.
- **The boss's shots** leave the two bytes that skip to the next useful part of the list. Both players then lose all their lives. Game Over and Continue keep the bytes and lead back to the start of the stage.
- **Three crates** on the second visit are thrown so that each disappears at an exact place. The low bytes of their positions, `4C C6 C7`, are a jump to the code that starts a stage.
- **Three objects** higher up have to be in the right places of the list: their numbers, `20 1C 1B`, are a call.
- **Zipper** has to fly past one exact point. His place on the screen and Chip's press of Down are read as a jump to the crates' positions.
- **The shot, frame 5,687:** Dale throws from under a fourth crate as Chip presses Down. The positions of the two players and of that crate turn the stage number into 10, and stage 10 plays the ending.
- Seven presses of A turn its pages. The last one is on frame 6,508.

| Part | Ends on frame |
|---|---|
| Stage, first visit, to the boss | 3,291 |
| Boss, to Game Over | 3,817 |
| Continue | 4,083 |
| Stage, second visit, to the shot | 5,687 |
| Last press of A | 6,508 |
| "- END -" complete | 6,644 |

6,508 isn't proved to be the least.

## Comparison
Dugongue published a [two-player wrong warp](https://youtu.be/Ceq6EYC48nA) before us, on December 25, 2026. We don't have its movie file, so this is measured from the video: the title appears on the same frame in both, and the ending and its last page turn come 919 frames (15.3 s) later than here. That puts its last press at about frame 7,427.

## Checks
- Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to 600 frames past "- END -".
- "- END -" answers the buttons as it does after normal play: 40 different presses on our own emulator, Subframe, and A on controller 1 in BizHawk too.
- Left and Right, or Up and Down, are never pressed together.
- The encode was drawn by Subframe from the same movie and checked against BizHawk.

## Thanks
**Dugongue**, for the route. We had found the crash on December 22 but no way from it to the ending. Watching his video frame by frame showed us one: Game Over at the first boss, Continue, and the setup with a crate and Zipper on the wires of the same stage. We worked out the bytes in memory and how to place them ourselves, and whether his are the same we don't know. All inputs here are ours, from power-on.
