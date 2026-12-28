This run loses its last life in Stage 1-1 and jumps straight to the ending. It uses one controller and nothing but its input, starting from power-on, on the US version.

## How it works

1. Ninja Gaiden does all its work once per frame. With eight enemies on screen, a throwing star and the timer to redraw it doesn't finish in time, and the next frame's interrupt cuts in while it's still working.
2. When the last life is lost, the game switches to another ROM bank. The cartridge takes that as five writes, one bit each, and the interrupt lands after the fourth.
3. The interrupt has to switch banks too, to play the music. The cartridge is still waiting for a fifth write, so every switch is off by one, and the game ends up in level data instead of the music code.
4. The CPU runs the level data as code. That leads into RAM, and there into a loop that passes the buttons being held, about 110 times per frame.
5. 62 frames of buttons set the stage number to the last stage, mark it as cleared and leave the loop. The game then plays what comes after the last stage, which is the ending.

The first two lives are lost on purpose. Only losing the last one switches banks that late in the frame.

## In more detail

Frame numbers count from 0 at power-on.

### Getting there (frames 0 to 5,608)

| Frame | What happens |
|---|---|
| 1,278 | first life lost |
| 2,589 | second life lost |
| 3,453 | picks up the throwing star |
| 4,051 to 4,216 | pause |
| 5,609 | health runs out, last life lost |

Everything on the last life prepares that one frame:

- **The timer still has three digits.** It's at 110. The game divides it by 10 once per digit, so three digits take about 1,000 cycles longer than one.
- **The throwing star** has to be in the air. It's worth about 1,600 cycles.
- **Eight enemies** have to be on screen. Without them the frame would be almost 13,000 cycles shorter.
- **His health runs out on that exact frame.** The hits before it are planned so that the last one lands while all of the above is true.

A pause stops the timer and the display at the top, but not the game's random counter, so the pause sets how these line up at the end.

### The long frame (frame 5,609)

A frame is about 29,780 CPU cycles:

| Cycles after the interrupt | What runs |
|---|---|
| 10,893 to 12,507 | the timer, turned into digits |
| 12,834 to 19,968 | the eight enemies |
| 22,476 to 29,527 | the sprites of the enemies |
| 29,553 | the death |
| 29,740 | the bank switch that gets cut |
| 29,778 | the next interrupt |

### Losing the bank

The cartridge (MMC1) takes a bank number one bit per write and changes banks on the fifth. The interrupt arrives after four. It does its own switches with five writes each, so the first write of each one completes the switch before it, and four are left waiting. The last switch before the music is meant for bank 3. The cartridge gets 24 instead, and with 8 banks that means bank 0.

The cartridge has a way to start over, but the interrupt doesn't use it.

### Level data as code

The music code would be at `$8000`. In bank 0 that's level data, which is mostly harmless as code. It gets stuck there at first, because an old interrupt from the sound chip comes back again and again. Every frame the picture interrupt starts the same walk again, three bytes further down in the stack. After 248 frames it reaches a spot where two of the instructions change a byte in the stack, and that blocks the sound chip's interrupt. The CPU gets through to a `JSR $0725`, into RAM. The picture is scrambled until the ending starts, about five seconds in all.

### The loop

`$0725` holds the level tiles that were drawn last, and after them the CPU runs on through the game's variables and back to the start. These have to be right for it to keep going:

- **The tiles** belong to one column of the level, 16 pixels wide. He dies with that column drawn last.
- **`$05` and `$07`** are the two sides of an enemy's position. Some values write to the cartridge, skip the buttons or turn the interrupt off.
- **`$20`** is `$41` while Right is held. Without Right it's `$40`, which is `RTI`, so Right is held the whole time.
- **`$3F`** is part of the speed of the enemy that started moving last. An ordinary enemy leaves `$FF`, a dog leaves `$FE`, and that ends the loop.
- **`$40`** is part of a level data address. He steps left on the frame of the death, which makes it `$54` instead of `$B4`.

### The buttons (frames 5,857 to 5,918)

The interrupt still reads the controller every frame. The buttons are at `$28`, and the registers it saves are at `$2D` to `$2F`. All of them run as code, so the buttons can be an instruction themselves, or set up a register for one:

| Frame | Instruction | What it does |
|---|---|---|
| 5,869 | `STY $65,X` | writes `$10` to `$6D`, the stage number |
| 5,874 | `INC $10DE` | counts `$DE` up to `$6D`, so it can be used as a pointer to the stage number |
| 5,875 to 5,887 | `DCP ($00,X)` | buttons `$C3`. On six of these frames it counts the stage number down through that pointer, past `$00`, until it's `$15`, the last stage |
| 5,897 | `SAX $86,Y` | writes to `$BE` and leaves `$8A` there, which marks the stage as cleared |
| 5,914 to 5,918 | `PHA` | fills the stack with return addresses |

On the next frame no buttons are held. `$20` is `RTI` then, which takes one of those addresses from the stack and leads back into the game's normal frame. The game checks for a cleared stage, looks up the scene that follows stage `$15`, and gets the ending. It starts on frame 5,919 and loads its own graphics, so it plays in full and clean, up to "THE END".

## Testing

It reaches the ending and plays through to "THE END" in BizHawk 2.11.1's cores (NesHawk and SubNESHawk), with the same inputs.

It doesn't work in Mesen 2.1.1 due to timing issues. It could probably be adapted to work there.

The new inputs were found with my own search tools, so the rerecord count isn't meaningful.

## Credits

- **eien86 and Scumtron:** the inputs on frames 0 to 173 are from [7532S](https://tasvideos.org/7532S)
- **Scumtron:** posted about the stage number and the table of scenes on the [TASVideos forum](https://tasvideos.org/Forum/Posts/450234)
- **TASVideos:** the [addresses of the game's variables](https://tasvideos.org/GameResources/NES/NinjaGaiden)

**Full writeup, with the code and every instruction:** [How it works](https://github.com/Cattn/ninja-gaiden-ace/blob/e23971c1cffd0a00a458270614d7346430369f9a/docs/how-it-works.md)
**Movie files, emulator and tests:** [ninja-gaiden-ace](https://github.com/Cattn/ninja-gaiden-ace)
