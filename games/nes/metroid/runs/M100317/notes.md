**Goal:** reach the game's best ending as fast as possible from power-on, by any means, with the ending shown as the game itself shows it: no garbled graphics, wrong colors, or stray text. Timing ends at the last input.

This run needs **117 input frames (1.947 s)**, counted on BizHawk 2.11.1 (NesHawk). Nothing is pressed after that. The ending is on screen from frame 130, and the whole of it plays through the credits to The End.

Any ending at all takes less: our Credits Warp run [M100285](https://toolassisted.run/runs/M100285/) has 94 frames, but it gets the worst of the five endings, in tinted colors and with one line of the credits in the wrong place.

## How it works
Password: `0Ma0z8 xy90Xh / VKKeea Q7aWKC` (three of its zeros are never typed: an empty place counts as 0)

- **The password holds code.** It names a start area that the game doesn't have, so the game jumps to a wrong address and crashes in a useful way. With A, B, Start, and Down held on frames 87 to 105, after Start, the crash ends inside the password in cartridge RAM, and the game runs it as code.
- **That code is a loop that reads the controller.** Once a frame it puts the buttons held on the stack, as one byte.
- **So the last 12 frames are typed code.** The button combinations on frames 106 to 117 are 12 bytes: the addresses of six places in the game's own program. Letting go of everything ends the loop, and the game runs the six in turn. They repair two values that the crash left wrong, clear a color tint, set the play time to zero, start the ending, and go back to the game's main loop.
- **Best ending:** the game picks one of five by the play time. With zero hours Samus takes off her suit and waves.
- Only controller 1 is used. Left and Right, or Up and Down, are never pressed together.

117 isn't proved to be the least.

## Checks
- Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to The End.
- Compared on our own emulator, Subframe, with the best ending of our full run of the game: music, palettes, and sprites are the same on each of 7,300 frames, once that run is given this one's item count and clocks.
- The encode was drawn by Subframe from the same movie and checked against BizHawk.

## Thanks
RandyCabbage: running code from the password was his lead, first shown in [M100273](https://toolassisted.run/runs/M100273/). The password, the typing, and the inputs here are ours.
