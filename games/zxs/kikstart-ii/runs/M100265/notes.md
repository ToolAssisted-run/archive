Kikstart II is a motorcycle trials racing game inspired by the TV series Kick Start. It's a simple 1v1 racer that tasks players with reaching the end of a series of courses as quickly as possible. The main selling point was the ability to create your own courses and race a friend on them.

### Game objectives

- Chimera build: Commit e9b742168 (2026-10-26 16:15 CET)
- Core and version: Fuse 2026-10-12 12:39 CEST (3e9981e5)
- Aims to perform arbitrary code execution with an interesting payload.

### Comments

This is a tool-assisted superplay of Kikstart II for the ZX Spectrum. At least, that's how it starts.

TAS timing (power on until last input): 3870 frames, 1:17.369

#### Overall structure

The ZX Spectrum version of Kikstart II is not the best put-together version; aside from it being literally impossible to complete many courses without crashing, it also has a number of bugs that corrupt memory.

There is a particular ramp combination that causes many problems; a ramp up leading to a ramp down that's exactly one row higher causes the bike to go into an invalid state. This exact combination appears in eight of the default 24 courses. Interactions with obstacles in the game can lead to all manner of unusual behaviours, including the bike throwing the rider off but continuing to be fully controllable (and invincible) anyway.

The interesting interaction for us is that with the wooden log; this corrupts the state further and skips most of the physics logic into the jumping logic. The jump arc in Kikstart II is defined as a series of six velocities before gravity takes over; by skipping into the jumping logic, the game continues reading velocities past this initial six and throws the bike into unexpected Y positions.

In order to draw the bike, the game keeps a buffer of a small area around the bike so it can redraw it when the frame updates and the bike is in a new position. When the Y position is near -128 or +127, the calculated start and finish of this area can wrap around and become much larger than intended, causing the buffer to overflow and write pixel data to an area of code which is later executed.

In default courses, this is difficult to exploit because the necessary ramp combination + following wooden log only appear in two courses, and neither of them contain pixel data in that region that could be interpreted as a jump instruction. Luckily, we have a course editor at our disposal.

In order to exploit this, we need to perform a series of steps:
1. Create a course that enables the glitch and contains the necessary layout to write a jump instruction somewhere usable.
2. Create a bootstrap located at the jump destination that allows for keyboard/joystick input of data.
3. Perform the glitch. Technically speaking, this is the ACE completed, but we want to do something interesting...
4. Use the bootstrap to write a more advanced loader.
5. Use the advanced loader to create our own full program.

#### The course

We start by immediately writing the necessary ramp combination + following wooden log. We then write a series of breeze blocks; sometimes while scrolling, these pixels can be interpreted as CALL PO,$E400; $E400 is the start of Course X, an area we have a large amount of control over.

All of the strips written so far, when reading their IDs as machine code, are completely harmless. Some are jumps conditional on flags that aren't set; the rest load things into the H and L registers, that never do anything. Once the breeze blocks are encountered, there are also writes to address $2221; as this is a ROM address, this is ignored. That means we can save this course to the jump destination and only write one course instead of two.

#### The bootstrap

The course editor allows you to write strips $00-$A4; $A5-$FF are not present. Fortunately we can make our bootstrap patch itself using the existing registers and adding them to the values we do actually write. When initially jumping to $E400, the registers are set as follows:
- AF = $DF9B
- BC = $C165
- DE = $C158
- HL = $C15F
- SP = $FFF6

When the course is run as code, HL is clobbered and ends up as $052F before it gets to our bootstrap at $E451, but we overwrite it anyway:

addr | hexadecimal | assembly    | notes
-----|-------------|-------------|--------------------------------------------------------------------------
E451 | 21 19 23    | LD HL,2319  |
E454 | 19          | ADD HL,DE   | HL = $2319 + DE ($C158) = $E471
E455 | 85          | ADD A,L     |
E456 | 86          | ADD A,(HL)  | A ($DF) += L ($71) + @HL (@$E471 = $8B) (=> A = $DB)
E457 | 77          | LD (HL),A   | @HL (@$E471) = A ($DB) ; we can't write $DB to $E471 directly
E458 | 23 23 23 23 | INC HL x4   |
E45C | 23 23 23    | INC HL x3   | HL += 7 (=> HL = $E478)
E45F | 77          | LD (HL),A   | @HL (@$E478) = A ($DB)
E460 | 23          | INC HL      | HL++ (=> HL = $E479)
E461 | 86          | ADD A,(HL)  | A ($DB) += @HL (@E479 = $23) (=> A = $FE)
E462 | 77          | LD (HL),A   | @HL (@$E479) = A ($FE) ; can't write $FE directly
E463 | 23 23 23 23 | INC HL x4   |
E467 | 23          | INC HL      | HL += 5 (=> HL = $E47E)
E468 | 82          | ADD A,D     |
E469 | 83          | ADD A,E     |
E46A | 83          | ADD A,E     |
E46B | 86          | ADD A,(HL)  | A ($FE) += D ($C1) + E ($58) + E ($58) + @HL (@$E47E = $82) (=> A = $F1)
E46C | 77          | LD (HL),A   | @HL ($E47E) = A ($F1) ; can't write $F1 directly
E46D | 23          | INC HL      | HL++ (=> HL = $E47F) ; set our writing start position
E46E | 28 28       | JR Z,E498   | ; Z is clear, so this is ignored - we're just lining things up
loop:| | |
E470 | 76          | HALT        | ; wait for the next frame
E471 | *DB 1F      | IN A,(1F)   | ; read Kempston joystick state
E473 | 87 87 87 87 | ADD A,A x4  |
E477 | 5F          | LD E,A      | E = (Kempston joystick state) * 16
E478 | *DB *FE     | IN A,(FE)   | ; read keyboard state; A & $F is always zero here, so this reads ASDFG
E47A | 83          | ADD A,E     |
E47B | 77          | LD (HL),A   | @HL = (Kempston joystick state) * 16 + (keyboard state)
E47C | 23          | INC HL      | HL++
E47D | 20 *F1      | JR NZ,E470  | if (Kempston joystick state) * 16 + (keyboard state) != 0 then goto loop

This will read and write one byte per frame until it reads a zero, at which point it falls through into the written code. So now we need to write it.

#### The glitch

The glitch has already been explained above; the only thing to note is that we wheelie to delay the activation of the glitch so that pixel values line up. There are a number of possible call sites, but I chose $E400 as this corresponds to the normally blank Course X.

#### The loader

Using inputs, we write a more advanced loader. But first, let's clear the screen:

addr | hexadecimal | assembly    | notes
-----|-------------|-------------|----------------------------------------------------------------------------
E47F | 21 FF 57    | LD HL,57FF  | HL = $57FF ; last pixel byte of screen RAM
E482 | 54          | LD D,H      |
E483 | 5D          | LD E,L      |
E484 | 13          | INC DE      | DE = $5800 ; first colour byte of screen RAM
E485 | 01 01 03    | LD BC,0301  | BC = $0301 ; number of colour bytes of screen RAM + 1
E488 | 36 3F       | LD (HL),3F  | @HL = $3F ; set colour to white ink, white paper
E48A | ED B0       | LDIR        | for i = 0 to BC @(DE++) = @(HL++) ; block copy
(     |             |             | ; because HL immediately reads the byte DE just wrote,
(     |             |             | ; this copies $3F across the whole block and makes
E48C | 3E 07       | LD A,07     | ; the whole screen white ink on white paper
E48E | D3 FE       | OUT (FE),A  | ; set border to white
E490 | 21 7F E4    | LD HL,E47F  | HL = $E47F ; reset our writing position
E493 | 18 DB       | JR E470     | goto loop

LD HL,5800 and LD BC,0300 would be cleaner, but they both require a $00 write which our bootstrap can't do. We settle for writing an extra byte before and after the colour part of screen RAM; this is harmless.

This runs, makes the screen white, then goes back into our bootstrap for a second program. For this program, we need to run it somewhere that won't be overwritten by our patch, so we write a copier to put it into RAM normally reserved for the printer.

addr | hexadecimal | assembly    | notes
-----|-------------|-------------|----------------------------------------------------------------------------
E47F | 21 8C E4    | LD HL,E48C  | HL = $E48C ; where our program to copy currently lives
E482 | 11 01 5B    | LD DE,5B01  | DE = $5B01 ; where our program is moving to
E485 | 0E 63       | LD C,63     | C = $63 ; the length of our program (B = 0 from clearing the screen)
E487 | ED B0       | LDIR        | for i = 0 to BC @(DE++) = @(HL++) ; block copy
E489 | C3 01 5B    | JP 5B01     | goto loader

The loader is written into $E48C and onwards, but the above code moves it to $5B01 before executing.

loader:
addr | hexadecimal | assembly    | notes
-----|-------------|-------------|----------------------------------------------------------------------------
5B01 | 31 FF 5B    | LD SP,5BFF  | ; move the stack pointer where it won't interfere with our writes
5B04 | FD 21 3A 5C | LD IY,5C3A  |
5B08 | ED 56       | IM 1        | ; set interrupts to system-managed - we're overwriting game's interrupts
5B0A | 21 FF 57    | LD HL,57FF  | HL = $57FF ; last pixel byte of screen RAM
5B0D | 11 FE 57    | LD DE,57FE  | DE = $57FE ; penultimate pixel byte of screen RAM
5B10 | 01 FF 17    | LD BC,17FF  | BC = $17FF ; number of pixel bytes of screen RAM - 1
5B13 | AF          | XOR A       | ; clear A
5B14 | 77          | LD (HL),A   | @HL = $00 ; set pixels to all paper
5B15 | ED B8       | LDDR        | for i = 0 to BC @(DE--) = @(HL--) ; block copy (reverse)
(     |             |             | ; clearing forwards requires $4000 and we can't write zeroes yet
5B17 | D9          | EXX         | ; exchange registers - we're keeping the second set for our byte reader
5B18 | 21 01 7F    | LD HL,7F01  | ; keyboard_row = $7F, bits_available = $01
5B1B | D9          | EXX         | ; exchange registers
command_loop:| | |
5B1C | CD 48 5B    | CALL 5B48   | get_byte() ; destination, low byte
5B1F | 5F          | LD E,A      | 
5B20 | CD 48 5B    | CALL 5B48   | get_byte() ; destination, high byte
5B23 | 57          | LD D,A      | DE = destination
5B24 | CD 48 5B    | CALL 5B48   | get_byte() ; length
5B27 | A7          | AND A       | ; set flags based on A's value
5B28 | 28 1C       | JR Z,5B46   | if A = 0 goto finish
5B2A | 4F          | LD C,A      | C = length
5B2B | 87          | ADD A,A     | ; top bit is a write/copy flag
5B2C | 38 0A       | JR C,5B38   | if (length > 127) goto command_copy
command_write:| | |
5B2E | CD 48 5B    | CALL 5B48   | get_byte() ; byte to write
5B31 | 12          | LD (DE),A   | @DE = byte
5B32 | 13          | INC DE      | DE++
5B33 | 0D          | DEC C       | C--
5B34 | 20 F8       | JR NZ,5B2E  | if C > 0 goto command_write
5B36 | 18 E4       | JR 5B1C     | goto command_loop
command_copy:| | |
5B38 | CB B9       | RES 7,C     | length -= 128
5B3A | CD 48 5B    | CALL 5B48   | get_byte() ; source, low byte
5B3D | 6F          | LD L,A      |
5B3E | CD 48 5B    | CALL 5B48   | get_byte() ; source, high byte
5B41 | 67          | LD H,A      | HL = source
5B42 | ED B0       | LDIR        | for i = 0 to BC @(DE++) = @(HL++) ; block copy
5B44 | 18 D6       | JR 5B1C     | goto command_loop
5B46 | EB          | EX DE,HL    | (DE, HL) = (HL, DE)
5B47 | E9          | JP (HL)     | ; resume the program execution
get_byte:| | |
5B48 | D9          | EXX         | ; exchange registers
5B49 | 1E 08       | LD E,08     | bits_needed = 8
get_bit:| | |
5B4B | 2D          | DEC L       | bits_available--
5B4C | 20 0B       | JR NZ,5B59  | if (bits_available > 0) goto extract_bit
5B4E | CB 04       | RLC H       | ; rotate-left is how keyboard rows are specified
5B50 | 38 01       | JR C,5B53   |
5B52 | 76          | HALT        | ; if keyboard_row = $FE wait for the next frame
5B53 | 7C          | LD A,H      |
5B54 | DB FE       | IN A,(FE)   |
5B56 | 4F          | LD C,A      | ; set row_bits
5B57 | 2E 05       | LD L,05     | bits_available = 5 ; one row is five keys
extract_bit:| | |
5B59 | CB 19       | RR C        | 
5B5B | CB1A        | RR D        | current_byte = (current_byte >> 1) | ((row_bits & 1) << 7), row_bits >>= 1
5B5D | 1D          | DEC E       | bits_needed--
5B5E | 20 EB       | JR NZ,5B4B  | if bits_needed > 0 goto get_bit
5B60 | 7A          | LD A,D      |
5B61 | 2F          | CPL         | A = ~current_byte
5B62 | D9          | EXX         | ; exchange registers
5B63 | C9          | RET         | return

This will read five bytes per frame from the keyboard; first we specify our destination address and how many bytes we wish to write or copy (setting the top bit of our length to 1 means we're copying rather than writing); if we're writing then we take all following bytes as data until we've written the number of bytes specified; if we're copying then we read two more bytes as a source address to copy from. We repeat this until we read a length of zero, at which point we jump to the final address specified.

#### The payload

I modded the game to make something that I thought was interesting enough to demonstrate ACE, and yet still thematic enough to the game that it wasn't generic. The inputs merely write this mod to memory; any byte in the current RAM state that didn't match the mod's RAM state gets overwritten. Many of these probably don't need to be written; many of them are fixing damage caused by the glitch but not all of the damaged code/data is read by the mod.

The mod is more extensive than the loaders and we're already past the point at which ACE has been achieved so I won't go into the same level of detail here, but a brief summary of the changes to the original game:
- $6500-$6517: this is part of the pixel data for the box graphic in the HUD. I changed the HUD drawing to display the score and the divider looked weird to me after doing so, so I removed it.
- $6675-$6681: this is one of the obstacle collision routines; I replaced the bounds to run this check for only strips 0x10-0x1F.
- $6762: this is the start of the routine that checks to see if the finish line has been crossed; I replaced it with a RET to skip this check and make the game loop endlessly
- $6825-$682C: this block copies the selected course into $9000; I also need it to copy into $E300, so this hooks into code at $DCE3.
- $683D-$6852: this sets the colour scheme; I replaced it with black-on-white.
- $6907-$6919: this colours the speedometer; I replaced it with black-on-white.
- $6936, $699E: this is part of the tile data for the box graphic in the HUD. As I've already changed the pixel data for the edge pieces, I don't want to draw the central divider tiles either.
- $6B5E-$6B71: another one of the obstacle collision routines; I replaced the bounds to run this check for only strips 0x10-0x1F.
- $8098: this sets the overall background colour scheme; I replaced it with black-on-white.
- $80D3: this is the start of the processing for player 2; I need to change some things before player 2's processing starts, so this hooks into code at $DC00.
- $8178: this is the end of the processing for player; I need to put things back as they were, so this hooks into code at $DC25.
- $9100-$95FF: these are strip definitions; I made some of my own.
- $9630-$9D2F: these are tile definitions; I made some of my own.
- $9DB8-$9E0B: this is unused in the original game; I put my code for drawing and updating LAST/HI score here.
- $B02A: this sets the HUD colour scheme; I replaced it with black-on-white.
- $B154: this makes phone boxes red; my new objects overwrite the phone box, so I change the target of this to make sure my objects aren't red.
- $B9CD: this controls where the game is sent on an interrupt; I point it to my new scoring routine.
- $BA37: this draws the top row of the HUD; I replaced it with a RET to skip this.
- $BA5B: this draws the bottom row of the HUD; I also replaced it with a RET to skip this.
- $BAA4-$BAC7: this is the timer increment routine; I made it the score increment routine instead.
- $BAD0-$BAFA: this is the live HUD update code; I'm using most of the same routines, just drawing five digits instead of four.
- $BB80-$BB8F: these are HUD labels; mine are different.
- $BBFA-$BBFF: this is the jump velocity table; I made the jump a bit more snappy as a compromise, as I didn't want to change the physics too much from the original game.
- $BDBE-$BDF1: another one of the obstacle collision routines; I replaced the bounds to run this check for only strips 0x10-0x1F.
- $C03D-$C055: this one seems to be checking for safe tiles for respawning; I replaced the bounds to run this check for only strips 0x00-0x0F.
- $C56C-$C5CF: this is the "can't land or drive fast on" obstacle collision routine; I changed the maximum allowable speed to 0, and of course replaced the bounds to run this check for only strips 0x10-0x1F.
- $DC00-$DDFF: this is Course P and Course Q in the original game; they're blank courses, so I put the bulk of my code in here.
- $DC00-$DC4E: this is now code to modify course reading code to point to a different bank depending on which player is being processed. In the original game, the current course is copied to $9000 and modified there to handle animated sprites. As we need to handle two players that may have their own entirely separate courses, we create two routines that change this bank; one to set it up for the first player, and one to set it up for the second player. The first player still reads from bank $9000, but the second player now reads from $E300 (Course W, which is also blank in the original game). It writes the bank number to $6B33, $6B60, $6B8B, $B18B, $B289, $B2CE, $BDBB, $C040, $C2FF, and $C57C.
- $DC50-$DCCC: this is now the track generator, placing obstacles spaced out between 6 and 18 strips apart and picking the obstacle at random from a weightings table; when not placing an obstacle it also picks a random ground strip.
- $DCCD-$DCE2: this is now a 16-bit LFSR to provide random numbers.
- $DCE3-$DCF3: this is now the race initialisation block copy, copies to both $9000 and $E300.
- $DCF4-$DCFC: this is now storage for generators and RNG seeds.
- $DD00-$DDDA: this is now the score handling routine, increases score only if the player is riding, updates LAST (and potentially HI) if the player falls off, resets score when the player respawns.
- $DDDB-$DDEE: this is now storage for scores
- $DDF0-$DDF7: this is now the obstacle weightings table
- $E400-$E4FF: this is Course X in the original game (which is also blank), and is used to seed our new levels. The course doesn't initially generate, so we hardcode an initial state to get things going.

Once we've finished writing the mod into memory, we need to actually start the game again:

addr | hexadecimal | assembly    | notes
-----|-------------|-------------|----------------------------------------------------------------------------
5BD4 | F3          | DI          | ; disable interrupts
5BD5 | 31 FC FF    | LD SP,FFFC  | ; put the stack pointer back where it was
5BD8 | ED 56       | IM 1        | ; set interrupts to game-managed
5BDA | FB          | EI          | ; enable interrupts
5BDB | C3 00 80    | JP 8000     | goto game_start

And then the game has fully become our modded version; it's fully playable too.

### Other comments

Kikstart II is a fun game to play with a friend. It's an awful game to play by yourself. The Amiga version is the best one, play that one instead.

Special thanks go to Paul Murray and Ed Knight for making the game, Sir Clive Sinclair for making the Spectrum, and everyone in the Speedtrum Specrunning community for keeping da speccy alive.
