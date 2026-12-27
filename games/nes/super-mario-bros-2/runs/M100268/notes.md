The last button is pressed on frame 19, 0.316 seconds after power-on. The game then plays its whole ending without further input: Subcon freed, the contributor screen, sleeping Mario, the cast and "The End".

**High Frequency, on MesenCE.** The controllers change more than once within a frame, so this run should not be compared with runs limited to one input per frame. It is timed on **MesenCE 2.2.1**. My 20-frame run ([M100261](https://toolassisted.run/runs/M100261/)) is timed on BizHawk's SubNESHawk core. The two emulators differ in timing and in power-on memory, so neither run is expected to work on the other.

**How to play it.** The inputs are in the attached Lua script, because an ordinary movie file holds one input per frame. The script only sets the two controllers and writes to no memory.

1. Use an NES controller in both ports, power-on RAM set to all zeros (the default), the random power-on options off, and no save file.
2. The script has to be running from power-on: load it, then power cycle the game.

**How it works**

1. The game reads each controller twice and tries again until both reads agree. Changing the buttons between the two reads keeps it reading past the next vertical blank. Its interrupt handler then starts again inside itself.
2. The sound code switches the program bank without recording it. An interrupt at that moment returns to the right address in the wrong bank.
3. One of those wrong returns lands in a loop that fills the zero page with `$80`, an instruction that does nothing. That makes a slide the processor can run along. It is complete on frame 15.
4. On frame 19 the controllers leave their bytes at the end of the slide. An instruction the glitched processor keeps repeating then counts the byte at `$00F6` down, so the button presses allow for that. By frame 27 the bytes read `20 56 E9`: `JSR $E956`, the game's own ending routine.
5. The music code had written `$00`, which would stop the processor, into the slide at `$00BE`. The music plays on and overwrites it with a harmless byte. On frame 27 the processor runs along the slide into the jump.

**What looks odd.** The first room of the ending is drawn with the wrong tiles, because its graphics were never loaded. The contributor screen shows zeros, because no level was played.

**Checks.** Played from a cold power-on in MesenCE 2.2.1 through "The End": all 10,250 frames and 21,165 controller reads match our own emulator. The attached script was run separately from a cold power-on, with the same memory at the end of every frame. We ran it from the command line, not through MesenCE's script window. A real console has not been tested. The encode was drawn by our emulator from the same inputs.

**Earlier work.** dillthepill08's "game end glitch", 11.612 s ([TASVideos 7280M](https://tasvideos.org/7280M)), also enters the ending through a jump written at `$00F6` with both controllers. It in turn improved on the run by Maru and total, and credits OnehundredthCoin's Super Mario Bros. 3 run for the same controller-reading exploit. No input was copied from any of them: every input here was found by our own search programs, from power-on.
