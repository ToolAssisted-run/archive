hi everyone! In this video, I used and abused the capabilities of **arbitrary code execution** to write a full operating system inside Super Mario World!

**EXPLANATION:**

**1. What? Writing with a controller?**

The SNES reads the controllers into memory at `$4218–$421F`. Through arbitrary code execution (ACE), the CPU ends up executing those bytes as instructions. So every combination of buttons we press is literally a tiny piece of machine code.

**2. Optimization**

Each frame only gives us about 3 useful bytes, so the loader writes our program into memory one tiny step at a time. To make it faster, it's optimized:

- repeated values are reused
- zeros use `STZ`
- the first byte of the code is written last so nothing runs half-written

**3. Hook**

The loader puts a small piece of code at `$7F8182`, inside a routine the game already calls every single frame. It's only 7 bytes: it sets the CPU to 8-bit mode, clears decimal mode (`CLD`, or the numbers go wrong and the screen turns red!), and jumps to our program.

**4. Writing the OS**

The operating system (about 11.8 KB of 65816 assembly) is written into WRAM at `$7FA000`. About 1,950 frames of inputs, roughly 32 seconds, are all it takes!

**5. C’est tout**

When the last byte lands, the hook jumps to `$7FA000`. The OS turns off interrupts, takes over the screen, and PNG OS replaces the game. It never returns to the game, because it runs forever on its own.

**Fun facts**

Icons, cursor and logo are real SNES sprites, and the text is drawn with background tiles.

**Notes**

Made with love by png :D

Claude helped me a lot with this project :)
