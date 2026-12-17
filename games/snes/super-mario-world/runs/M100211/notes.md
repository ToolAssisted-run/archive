hi everyone! In this video, I made Pac-Man run on a SNES, inside Super Mario World with ACE (arbitrary code execution). No cheats, no modified console. Just a Super Mario World cartridge and an inhuman sequence of inputs :P

## Wait, how is that even possible?

Super Mario World has a bug called arbitrary code execution (ACE). With the right button presses, the game starts treating the controller data as a program. That means that every combination of buttons you press is literally a piece of code the console runs. I used this to type a whole program into the console's memory, 16 bytes per frame, and then replaced Mario with something else (like an operating system and a music player). This time it's the full PAC-MAN (Namco) game!

## Why is this hard?

The NES and the SNES are different consoles, so you can't just copy a NES game over:

- The NES processor is a close cousin of the SNES one, so the game's code can run almost as it is.
- But the graphics, the sprites, the colors and the controller work completely differently on both machines. The game talks to the NES chips directly, and those chips don't exist on the SNES.

So I wrote a "translator" that sits between the game and the SNES. Every time Pac-Man tries to talk to the NES hardware (like a button press), it gets redirected to the translator, which fakes the NES chip and sends the result to the SNES screen.

## How long does it take?

Everything (including the translator, full PAC-MAN ROM and the preparation) is loaded in 1140 frames, approximately 19 seconds!

## Known issues

- No sound yet (the NES sound chip isn't emulated).
- Some screens transitions don't draw correctly :P

## For the curious (technical details)

- The game runs in the 65816's 6502 "emulation mode", so it's the original code, just patched in the places that touch the hardware.
- 17 different hooks emulate the NES PPU registers, the sprite DMA and the controller port.
- The SNES NMI vector is inside Mario's ROM, so I couldn't use it. The game's "wait for NMI" loops (4 of them) call my own routine, which waits for the real vblank and then calls the game's NMI handler by software.
- A shadow copy of the screen is sent to the SNES video chip every frame during vblank.
- Boot code: 432 bytes. Translator: 1.9 KB. Game: 16 KB of code + 8 KB of graphics.

## Notes

No ROM is included, and the inputs aren't shared because they contain the game's code.

Made with love by png :D

Claude helped me on this project :)
