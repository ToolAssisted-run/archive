From power-on to the ending with a password that holds code, in **87 input frames (1.448 s)**, counted on BizHawk 2.11.1 (NesHawk) and timed to the last input. Nothing is pressed after that. The ending is on screen from frame 114, and the whole of it plays to The End.

It is **7 frames (0.12 s) shorter** than our own [M100285](https://toolassisted.run/runs/M100285/), but **most of the ending is garbled**, which it wasn't there:

- **The Samus scene** (frames 114 to 1,918): Samus is a heap of letters and blocks, and the stars are letters and small shapes. The first credits, from STAFF to MAIN PROGRAMMERS, stand over the scene all the time, and the message to the player is printed across them. On frame 1,327 the heap breaks up into loose pieces.
- **The credits** don't scroll in from below. From frame 2,617 on they appear in the middle of the screen, a few lines at a time, and then scroll up. Old lines stay between the new ones, so names come twice and some run together (ZAHYAKKANJIMA). The first credits aren't shown again.
- **The End** stands below GUNPEI YOKOI, COPYRIGHT 1986, and NINTENDO, which should have scrolled away. It is complete and readable, and it comes 3 frames earlier than in M100285, on frame 7,449. It also shows once before, in the middle of the credits.

## How it works
Password: `00f1eR 4gIWWI / VfHecP c0eWU1`

- **The password holds code.** It names a start area that the game doesn't have, so the game jumps to a wrong address, and a copy loop there runs over the stack. With A, B, Start, and Down held on frames 83 to 87, right after Start, that loop ends with a jump into the password in cartridge RAM. The game runs it as code.
- **The code** starts the ending, replaces one value that the crash left wrong, and goes back to the game's main loop. The value holds the cartridge's memory layout; as the crash leaves it, the game hangs.
- **Why it is garbled:** the value it stores ($1D) lets the game run, but isn't the right one. It gives the game one screen of text memory in place of two, so the credits land on the scene and on each other. It also makes Samus and the letters share the same tiles. With the right value set by hand, as a test, the credits and The End are in order again. The crash also leaves the cartridge's RAM switched off; M100285 repairs both, which costs bytes.
- **Typed backwards.** A writes a letter. With B held, each release of A steps back one place, so tapping A types backwards, as fast as forwards: two frames a letter. The password is typed in frames 24 to 81, most of it backwards. Three of its 24 places are never typed; an empty place counts as 0.
- Only controller 1 is used. Left and Right, or Up and Down, are never pressed together.

## Comparison
[M100273](https://toolassisted.run/runs/M100273/) by RandyCabbage has 124 frames in FCEUX, whose movie starts with one blank frame. Without it, as on BizHawk, the same input is 123 frames. On that count this run is **36 frames (0.60 s) shorter**.

| Frame, counted as on BizHawk | M100273 | M100285 (ours) | This run |
|---|---|---|---|
| Start pressed on the finished password | 113 | 87 | 82 |
| Last input | 123 | 94 | 87 |

The gain over M100285 is a password that takes 5 frames less to type, and 2 frames less after Start.

87 isn't proved to be the least.

## Checks
Replayed from power-on in BizHawk 2.11.1 (NesHawk) to The End. The encode was drawn by our own emulator, Subframe, from the same movie and checked against BizHawk.

## Thanks
RandyCabbage: running code from the password was his lead, and M100273 was the first run in this category. The password, the typing, and the inputs here are ours.
