This run beats Flash Man, breaks out of Heat Man's stage and jumps straight to the ending. It uses only controller input, starting from power-on, on the Japanese version (Rockman 2).

## How it works

1. Every stage is split into rooms, and the game remembers where each room's left and right edges are. If the game lags at one exact moment while Mega Man climbs a ladder, it writes down a nonsense left edge. So the wall at the start of Heat Man's stage is gone.
2. Mega Man walks left, out of the stage. There's nothing real out there, so the game reads whatever data comes next and loads pieces of the dragon boss from Wily's first stage.
3. One of the pieces hits him. The game mixes up the little hit effect with one of his own shots, looks up what that "shot" should do, and jumps to an address that isn't code.
4. From there it lands on the part of memory that holds the buttons being pressed, and runs those as code.
5. The buttons held on that frame are the instruction `JMP $C269`, which is the game's own code for starting the ending.

Flash Man is beaten first because he gives Item 3, which is needed for the lag and for getting back to the start of the stage.

## In more detail

Frame numbers count from 0 at power-on.

### The opening (frames 0 to 10,009)

The menus, Flash Man, and Heat Man's stage up to the ladder are based on [Shinryuu's published TAS](https://tasvideos.org/4410M), with changes in Flash Man's stage and fight. Those save two frames in the stage and one in the fight. After the fight the game waits for a frame count that's a multiple of 8, and three frames are enough to reach the one before, so everything after it comes 8 frames sooner.

### Breaking the wall (frame 10,498)

When Mega Man climbs back into an earlier room, the game looks up that room's size in another ROM bank to work out its left edge. If the once-a-frame interrupt arrives while the bank is being switched, the bank switch plays the music itself before it returns, and doesn't save the X and Y registers. The game then calculates the left edge from garbage and gets screen `$F7`. The camera only stops at that exact screen, so nothing stops it anymore.

The window is 22 CPU cycles wide, and the game's work on that frame has to run about 29,650 cycles, nearly a whole frame of 29,780. A normal busy frame here reaches about 20,000. The rest comes from:

- **A heavy music frame.** Every 768 frames the music starts many notes at once.
- **The appearing blocks.** Their sound costs the most one frame after it starts. Opening the weapon menu stops the blocks but not the music, so the pause from frame 10,069 to 10,341 lines the two up.
- **Item 3,** which is just landing on the floor at that moment.
- **Start and B** pressed on the same frame. The game refuses both, but checking them still takes time.

### The walk back (frames 10,499 to 12,109)

Item 3 is needed again for a high wall and two gaps. At the gaps Mega Man jumps first and throws it in mid-air, so there's no waiting for it.

### Outside the stage

The game loads enemies from a table sorted by screen number. Left of the stage the screen number wraps around to `$FF`, which is higher than every entry, so it reads on into other data and finds parts of the Mecha Dragon. Turning right and then left again makes it go back through the table and load five of them at once.

### The hit (frame 12,236)

When a dragon part touches Mega Man, the game creates the small hit effect and then writes the dragon's own flags onto it by mistake. One of those flags means "this is a weapon shot". On the next frame the game looks up the code for that weapon, reads far past the end of the table, and jumps to `$36A0`.

### Running the picture chip's registers (frame 12,237)

`$36A0` is a mirror of the picture chip's registers, and the CPU treats whatever it reads there as code:

| Address | Bytes read | Instruction |
|---|---|---|
| `$36A0` | `91 91` | `STA ($91),Y` |
| `$36A2` | `11 11` | `ORA ($11),Y` |
| `$36A4` | `20 20 20` | `JSR $2020` |
| `$2020` | `20 20 00` | `JSR $0020` |

The third one reads `$2004`, the sprite memory. While the screen is being drawn, it returns the sprite byte the chip is looking at right then, and only `$20` works. The health bar is made of sprites at fixed heights, and one of them always sits at `$20`. So the crash has to happen at the right moment while the chip goes through its sprite list.

### The buttons

The game keeps the held buttons right behind the camera position, at `$0023`:

| Address | Value | What it is |
|---|---|---|
| `$0020` | `FF 00 00` | the camera screen and two zeros, run as a harmless instruction |
| `$0023` | `4C` | controller 1 now: Left, Select, Start |
| `$0024` | `69` | controller 2 now: Left, Down, Start, A |
| `$0025` | `C2` | controller 1 one frame earlier: Right, Left, B |

`4C 69 C2` is `JMP $C269`, and the ending starts.

Normally the game turns the picture off before the ending. Here it's still on, so the ending's graphics land in the wrong places and the screen is garbage for about a minute. The credits set up their own screen again, so they're clean.

## Testing

It reaches the ending and plays through the credits in BizHawk 2.11.1's cores (NesHawk and SubNESHawk) and in Mesen 2.1.1, with the same inputs.

The last step depends on exact power-on timing. In my own emulator the ending starts at 5 of 24 power-on offsets. It hasn't been tested on a console.

The new inputs were found with my own search tools, so the rerecord count isn't meaningful.

## Credits

- **Shinryuu:** most of the inputs up to 2:46, from [4410M](https://tasvideos.org/4410M)
- **Bisqwit and FinalFighter:** worked out the bank switch bug in [2008](https://tasvideos.org/Forum/Posts/162678)
- **FinalFighter:** found that it can break a room's left edge in 2009 ([1](https://tasvideos.org/Forum/Posts/189407), [2](https://tasvideos.org/Forum/Posts/211597)), and posted the address of the ending in [2014](https://tasvideos.org/Forum/Posts/375223)
- **FinalFighter and pirohiko:** earlier work on [running code in this game](https://tasvideos.org/Forum/Posts/375372) and the [ending glitch in the first Mega Man](https://tasvideos.org/2601M)

**Full writeup, with the code and addresses:** [How it works](https://github.com/Cattn/mm2-ace/blob/c5f0fe90496d13335afbcc1bbd15f78fc805147c/docs/how-it-works.md)
**Movie files, emulator and tests:** [mm2-ace](https://github.com/Cattn/mm2-ace)
