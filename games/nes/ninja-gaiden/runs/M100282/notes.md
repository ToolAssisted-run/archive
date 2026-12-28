This run loses its last life in Stage 1-1 and jumps straight to the ending. It uses one controller and nothing but its input, starting from power-on, on the US version.

## How it works

1. Ninja Gaiden does all its work once per frame. With eight enemies on screen, a throwing star and the score to redraw it doesn't finish in time, and the next frame's interrupt cuts in while it's still working.
2. When the last life is lost, the game switches to another ROM bank. The cartridge takes that as five writes, one bit each, and the interrupt lands after the fourth.
3. The interrupt has to switch banks too, to play the music. The cartridge is still waiting for a fifth write, so every switch is off by one, and the game ends up in level data instead of the music code.
4. The CPU runs the level data as code. That leads into RAM, and there into a loop that passes the buttons being held, about 67 times per frame.
5. 44 frames of buttons set the stage number to the last stage, mark it as cleared and leave the loop. The game then plays what comes after the last stage, which is the ending.

The first two lives are lost on purpose. Only losing the last one switches banks that late in the frame.

## In more detail

Frame numbers count from 0 at power-on.

### Getting there (frames 0 to 14,132)

| Frame | What happens |
|---|---|
| 1,839 | first life lost |
| 4,282 | second life lost |
| 6,495 | picks up the throwing star |
| 10,320 | the score reaches 10,000 points |
| 14,133 | the timer runs out, last life lost |

Everything on the last life prepares that one frame:

- **The score needs three digits.** The game divides it by 10 once per digit, so 110 (shown as 11000) takes about 1,000 cycles longer than a single digit.
- **The throwing star** has to be in the air. It's worth about 1,500 cycles.
- **Eight enemies** have to be on screen. Without them the frame would be over 13,000 cycles shorter.
- **The timer does the killing.** When it runs out he dies on that exact frame, whatever his health is, so the enemies can be gathered for it.

The run also pauses twice, from frame 2,233 to 2,313 and from 11,872 to 12,029. A pause stops the timer and the score display, but not the game's random counter, so the pauses set how these line up at the end.

### The long frame (frame 14,133)

A frame is about 29,780 CPU cycles:

| Cycles after the interrupt | What runs |
|---|---|
| 10,861 to 12,478 | the score, turned into digits |
| 12,805 to 20,820 | the eight enemies |
| 23,419 to 29,547 | the sprites of the enemies |
| 29,555 | the death |
| 29,742 | the bank switch that gets cut |
| 29,780 | the next interrupt |

### Losing the bank

The cartridge (MMC1) takes a bank number one bit per write and changes banks on the fifth. The interrupt arrives after four. It does its own switches with five writes each, so the first write of each one completes the switch before it, and four are left waiting. The last switch before the music is meant for bank 3. The cartridge gets 24 instead, and with 8 banks that means bank 0.

The cartridge has a way to start over, but the interrupt doesn't use it.

### Level data as code

The music code would be at `$8000`. In bank 0 that's level data, which is mostly harmless as code. It gets stuck there at first, because an old interrupt from the sound chip comes back again and again. Every frame the picture interrupt starts the same walk again, three bytes further down in the stack. After 248 frames it reaches a spot where two of the instructions change a byte in the stack, and that blocks the sound chip's interrupt. The CPU gets through to a `JSR $0725`, into RAM. The picture is scrambled for these four seconds.

### The loop

`$0725` holds the level tiles that were drawn last, and after them the CPU runs on through the game's variables and back to the start. These have to be right for it to keep going:

- **The tiles** belong to one column of the level, 16 pixels wide. He dies with that column drawn last.
- **`$20`** is `$41` while Right is held. Without Right it's `$40`, which is `RTI`, so Right is held the whole time.
- **`$3F`** is part of the speed of the enemy that started moving last. An ordinary enemy leaves `$FF`, a dog leaves `$FE`, and that ends the loop.
- **`$40`** is part of a level data address. He steps left on the frame of the death, which makes it `$54` instead of `$B4`.

### The buttons (frames 14,382 to 14,425)

The interrupt still reads the controller every frame. The buttons are at `$28`, and the registers it saves are at `$2D` to `$2F`. All of them run as code, so the buttons can be an instruction themselves, or set up a register for one:

| Frame | Instruction | What it does |
|---|---|---|
| 14,400 to 14,408 | `INC $B4,X` | X is `$B9`, and `$B4 + $B9` wraps around to `$6D`, the stage number. Over four of these frames it counts from `$00` up past `$FF` to `$15`, the last stage |
| 14,403 | `STA ($00),Y` | writes `$BF` to `$BE`, which marks the stage as cleared |
| 14,424 | `PHA` | fills the stack with `$D5` |
| 14,425 | `STA ($80,X)` | breaks the loop. An `RTI` takes `$D5D5` from the stack and leads back into the game |

`$D5D5` is part of the code that runs after a boss fight. It sees that the timer has run out and goes to a normal death. After that the game checks for a cleared stage, looks up the scene that follows stage `$15`, and gets the ending. It starts on frame 14,639 and loads its own graphics, so it plays in full and clean, up to "THE END".

## Testing

It reaches the ending and plays through to "THE END" in BizHawk 2.11.1's cores (NesHawk and SubNESHawk), with the same inputs.

It doesn't work in Mesen 2.1.1. The music's drum samples can disturb a controller read, and Mesen starts the sound chip at a different point, so the game gets other buttons than in BizHawk from frame 279 on.

The new inputs were found with my own search tools, so the rerecord count isn't meaningful.

## Credits

- **eien86 and Scumtron:** the inputs on frames 0 to 179 are from [7532S](https://tasvideos.org/7532S). Three later stretches were searched starting from their route, and parts of it are still in there
- **Scumtron:** posted about the stage number and the table of scenes on the [TASVideos forum](https://tasvideos.org/Forum/Posts/450234)
- **TASVideos:** the [addresses of the game's variables](https://tasvideos.org/GameResources/NES/NinjaGaiden)

**Full writeup, with the code and every instruction:** [How it works](https://github.com/Cattn/ninja-gaiden-ace/blob/c17e1a969ec05c47e5f21c82fef5d199e1914091/docs/how-it-works.md)
**Movie files, emulator and tests:** [ninja-gaiden-ace](https://github.com/Cattn/ninja-gaiden-ace)
