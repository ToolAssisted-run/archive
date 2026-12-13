hi everyone! In this video, I used and abused the capabilities of arbitrary code execution to write a full operating system inside Super Mario World!

**EXPLANATION:**

## 1. What? Writing with a controller?

The SNES reads the controllers into memory at `$4218–$421F`. Through arbitrary code execution (ACE), the CPU ends up executing those bytes as instructions. So every combination of buttons we press is literally a tiny piece of machine code.

## 2. Optimization (and Turbo)

Each frame only gives us about 3 useful bytes, so the first loader writes code one tiny step at a time: repeated values are reused, zeros use `STZ`, and the first byte of the code is written last so nothing runs half-written. But that's way too slow for a whole OS, so I built a 2-stage turbo loader: the slow loader only writes a small bootstrap, which then copies bytes straight from the controller inputs into memory, up to 16 bytes per frame (8 from the auto-read + 8 read by hand from a multitap)! On top of that, the data is compressed with a python based LZ compressor script, which helps a lot!

## 3. Hook

The loader puts a small piece of code at `$7F8182`, inside a routine the game already calls every single frame. It's only 7 bytes: it sets the CPU to 8-bit mode, clears decimal mode (`CLD`, or the numbers go wrong and the screen turns red!), and jumps to our program :P

## 4. Writing the OS

The operating system (about 14.4 KB of 65816 assembly) is written into WRAM at `$7FA000`. Along with a chess game (9.4 KB, at `$7E8000`) and a dev tools app (5.7 KB, at `$7EB000`), that's about 30 KB of code and data, and it all arrives in roughly 1,215 frames of inputs. About 20 seconds!

## 5. C'est tout

When the last byte lands, the hook jumps to `$7FA000`. The OS turns off interrupts, takes over the screen, and the OS replaces the game. It never returns to the game, because it runs forever on its own.

## What's inside PNG OS

Hex viewer, calculator, notes, an image viewer, a wallpaper switcher (day, sunset, night, teal and pink), a chess game with a CPU opponent, and **DEV TOOLS** (hex editor, RAM search, RAM cleaner and a shell that receives and runs new code live).

## Fun facts

Icons, cursor and logo are real SNES sprites, and the text is drawn with background tiles.

## Notes

Made with love by png :D
Claude helped me on this project :)
