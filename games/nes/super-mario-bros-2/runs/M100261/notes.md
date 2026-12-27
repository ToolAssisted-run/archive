The last button is pressed on frame 20, 0.333 seconds after power-on. The game then plays its whole ending without further input: Subcon freed, the contributor screen, sleeping Mario, the cast and "The End".

**High Frequency.** The controllers change more than once within a frame, so the movie needs BizHawk's **SubNESHawk** core. It should not be compared with runs limited to one input per frame.

**How it works**

1. The game reads each controller twice and tries again until both reads agree. Changing the buttons between the two reads keeps it reading past the next vertical blank. Its interrupt handler then starts again inside itself. Frame 6 is the first frame in which the game reads the controllers at all.
2. The sound code switches the program bank without recording it. An interrupt at that moment returns to the right address in the wrong bank.
3. One of those wrong returns lands in a loop that fills the zero page with `$80`, an instruction that does nothing. That makes a slide the processor can run along.
4. On frame 20, four reads with both controllers leave `20 56 E9` at `$00F6`: `JSR $E956`, the game's own ending routine.
5. The music code had written `$00`, which would stop the processor, into the slide at `$00BE`. No more input is needed: the music plays on, and its next notes overwrite that byte with harmless ones. On frame 32 the processor runs along the slide into the jump.

**What looks odd.** The first room of the ending is drawn with the wrong tiles, because its graphics were never loaded. The contributor screen shows zeros, because no level was played.

**Checks.** Replayed from a cold power-on in BizHawk 2.11.1 (SubNESHawk, default power-on RAM): all 10,250 frames and 21,212 controller reads match our own emulator. Other power-on RAM patterns and a real console have not been tested. The encode was drawn by our emulator from the same movie.

**Earlier work.** The fastest published run we know of is dillthepill08's "game end glitch", 11.612 s ([TASVideos 7280M](https://tasvideos.org/7280M)), on the same ROM and core. It also enters the ending through a jump written at `$00F6` with both controllers. It in turn improved on the run by Maru and total, and credits OnehundredthCoin's Super Mario Bros. 3 run for the same controller-reading exploit. No input was copied from any of them: every input here was found by our own search programs, from power-on.
