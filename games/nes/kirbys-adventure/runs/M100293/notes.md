The last button is pressed on **frame 16, 0.266 seconds after power-on**. The game's ending then plays without further input: its seven scenes, from Whispy Woods to King Dedede, with the staff's names below each, and "THE END", which fades in about 92 seconds after power-on.

**The ending is silent.** The run jumps past the code that would start the music, so nothing is heard after the first moments of power-on. BizHawk plays it silent too.

**High Frequency.** The controllers change more than once within a frame, so the movie needs BizHawk's **SubNESHawk** core. It should not be compared with runs limited to one input per frame.

**Conditions**

- ROM: Kirby's Adventure (USA)
- Core: BizHawk 2.11.1, SubNESHawk
- Power-on: BizHawk's default RAM pattern and clock phase, empty save, no reset
- Ending: all credits scenes with the staff's names, through "THE END"; timed to the last input
- Two controllers. Left and Right, or Up and Down, are never pressed together.

**How it works**

1. In every vertical blank the game reads both controllers, again and again until two reads agree. Nothing stops this interrupt from starting again inside itself. On frames 10 to 15 the buttons keep changing between reads (150 to 156 reads a frame), so each interrupt is still at work when the next one starts. The stack grows down by 78 bytes.
2. At that depth, the low byte of the return address that frame 16's interrupt saves lies at `$01A5`. The same interrupt then writes 1 to `$01A5`. So it returns to the wrong place, and a few instructions later the processor is running the bytes at `$0037`, just before the ones the controllers left.
3. Those bytes are `9A 20 36 E5` at `$003A`. `36 E5` comes from both controllers on frame 6, and `9A 20` from both on frame 16. As code they are `TXS` and `JSR $E536`: move the stack to a safe place, and jump into the middle of an instruction shortly before the game's own credits routine.
4. Read from there, the bytes at `$E536` begin with `CLI`, which turns interrupts back on, and lead on to the credits at `$E541`. The game draws the panel with the staff's names in such an interrupt, so without that `CLI` the names would be missing.

**Checks.** Replayed from a cold power-on in BizHawk 2.11.1: all 5,900 frames and 24,504 controller reads match our own emulator, Subframe, which drew the encode from the same movie. **It has not been played on a real console.** For information: in RatNES, another NES emulator, the same inputs reach "THE END", with the staff's names in every scene, from all 66 power-on states of our test with an empty, a used, a played or a random save, in all 24 clock phases with the first two. They fail if one byte of the cartridge's save memory, `$602C`, is `$FF`, as it can be in a cartridge that was never started; the game itself had set it to 0 or 1 in every save we made. These are simulated starts, not a chance on a console.

**Other runs**

- Mochi64 [posted a 19-frame run](https://x.com/supermochi64/status/2137278509999595686) on December 27, 2026, before this one was published. It is a High Frequency run with two controllers too, and counts the same way, up to and including the frame of the last input. The post doesn't name its ROM version.
- OnehundredthCoin, ["Kirby's Adventure DPCM"](https://tasvideos.org/UserFiles/Info/637810967022224841), 240 frames, uploaded to TASVideos on February 22, 2022: the earliest known run of this kind that we have found. By its author's description it too runs controller input as code and jumps to the credits, and the credits music doesn't load. We found our way in from the ROM, and read only that run's page.

No input was copied from any run: every input here was found by our own search programs, from power-on. 16 frames isn't proved to be the least.
