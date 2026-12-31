From power-on to the ending with a password that holds code, in **94 input frames (1.564 s)**, counted on BizHawk 2.11.1 (NesHawk) and timed to the last input. Nothing is pressed after that. The ending is on screen from frame 120, and the whole of it plays through the credits to The End.

It is **2 frames (0.03 s) shorter** than our own [M100275](https://toolassisted.run/runs/M100275/), and the Samus scene, which was garbled there, is now the game's own but for a color tint.

**One line of the credits comes early:** a "CONVERTED BY" stands under KIYOTAKE. The crash leaves the credits' page counter at 3, so just before the ending starts the game prints a line of page 3, and it stays there.

**The colors are tinted:** the crash leaves two of the NES's color emphasis bits on (red and green) for the whole ending, so the blue credits look teal. Everything else in the message, the credits, and The End is as it should be.

## How it works
Password: `z0XYKW nzXCPP / Oeec?W x0yxp0`

- **The password holds code.** It names a start area that the game doesn't have, so the game jumps to a wrong address, and a copy loop there runs over the stack. With A, B, Start, and Down held on frames 90 to 94, after Start, that loop ends with a jump into the password in cartridge RAM. The game runs it as code.
- **The code** repairs two values that the crash left wrong, starts the ending, and goes back to the game's main loop. One holds the cartridge's memory layout; as the crash leaves it, the game hangs. The other turns the cartridge's RAM back on, which the ending reads. M100275 repaired only the first.
- **Ending 1 of 5, the worst:** Samus stays in her suit and turns her back. The game picks the ending by the play time stored in the password. Here those bytes are part of the code, and they read as a very long time.
- **Typed backwards.** A writes a letter. With B held, each release of A steps back one place, so tapping A types backwards, as fast as forwards: two frames a letter. The password is typed in frames 24 to 86, most of it backwards, going round it a little more than once. Three of its 24 places are never typed; an empty place counts as 0.
- Only controller 1 is used. Left and Right, or Up and Down, are never pressed together.

## Comparison
[M100273](https://toolassisted.run/runs/M100273/) by RandyCabbage has 124 frames in FCEUX, whose movie starts with one blank frame. Without it, as on BizHawk, the same input is 123 frames. On that count this run is **29 frames (0.48 s) shorter**.

| Frame, counted as on BizHawk | M100273 | M100275 (ours) | This run |
|---|---|---|---|
| Start pressed on the finished password | 113 | 91 | 87 |
| Last input | 123 | 96 | 94 |

The gain over M100275 is a password that takes 4 frames less to type. After Start it needs 2 frames more.

94 isn't proved to be the least.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to The End. The encode was drawn by our own emulator, Subframe, from the same movie and checked against BizHawk.

## Thanks
RandyCabbage: running code from the password was his lead, and M100273 was the first run in this category. The password, the typing, and the inputs here are ours.
