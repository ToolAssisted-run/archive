From power-on to the ending with a password that holds code, in **96 input frames (1.597 s)**, counted on BizHawk 2.11.1 (NesHawk) and timed to the last input. Nothing is pressed after that. The ending is on screen from frame 123, and the whole of it plays through the credits to The End.

**The picture has a flaw:** Samus is in the wrong colors, and from about 0:22 to 0:32 she breaks up into stray sprites. The message, the credits, and The End are as they should be.

## How it works
Password: `00iWpj XAZIK8 / 7yesJD R0eWY0`

- **The password holds code.** It names a start area that the game doesn't have, so the game jumps to a wrong address, and a copy loop there runs over the stack. With A, B, Start, and Down held after Start, that loop ends with a jump into the password in cartridge RAM. The game runs it as code.
- **The code** starts the ending, repairs one value that the crash left wrong, and goes back to the game's main loop. That value holds the cartridge's memory layout; as the crash leaves it, the game hangs.
- **The flaw** comes from a second value, which this password leaves as it is: it switches the cartridge's RAM off, and the ending reads that RAM. A password that repairs both takes longer to type: 111 frames in the best one played so far.
- **Typed backwards.** A writes a letter. With B held, each release of A steps back one place, so tapping A types backwards, as fast as forwards: two frames a letter. The password is typed that way in frames 24 to 90, going round it twice. Four of its 24 places are never typed; an empty place counts as 0.
- Only controller 1 is used. Left and Right, or Up and Down, are never pressed together.

## Comparison
[M100273](https://toolassisted.run/runs/M100273/) by RandyCabbage has 124 frames in FCEUX, whose movie starts with one blank frame. Without it, as on BizHawk, the same input is 123 frames. On that count this run is **27 frames (0.45 s) shorter**.

| Frame, counted as on BizHawk | M100273 | This run |
|---|---|---|
| Start pressed on the finished password | 113 | 91 |
| Last input | 123 | 96 |

96 isn't proved to be the least.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to The End. The encode was drawn by our own emulator, Subframe, from the same movie and checked against BizHawk.

## Thanks
RandyCabbage: running code from the password was his lead, and M100273 was the first run in this category. The password, the typing, and the inputs here are ours.
