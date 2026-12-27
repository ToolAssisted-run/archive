Warps from power-on to the ending with a password that contains machine code. The last input is on frame 124 of the FCEUX movie (123 frames plus one blank frame FCEUX needs at the start).

**This run was made with AI (Claude).**

## How it works

- Password: `000237 s4g59N / LV8874 JBp0p0`
- The password makes the game run off into a bad jump. With the right buttons held on both controllers after Start, that jump lands in the decoded password data in cartridge RAM, and the game runs it as code.
- The code: `JSR $D8C7` (start the ending), `LSR A`, `STA $25`, `ADC $5F,X`, `JSR $C481` (turn the display on), `JMP $C0BC` (back to the main loop).
- The password alone is not enough. Controller 1 holds A+Up and controller 2 holds Right+Up+Select+B on exact frames after Start. No Left+Right or Up+Down is used.

## What was checked

- FCEUX 2.1.4a: plays from power-on into the scrolling credits. It was not watched all the way to The End there.
- BizHawk NES core: the same input without the first blank frame plays from power-on to The End. The video was recorded from this core.

## Known flaws

- The first credits page overlaps the GREAT !! text and the colours are slightly tinted. Both come from leftover values in memory that there was no room in the password to fix.
- Pressing Start on frame 112 is the earliest that worked in the search. It is not proven to be the fastest possible.
