This run beats the Stage 1 boss and jumps straight to the ending. It uses two players, the 30-life code and only controller input, starting from power-on.

## How it works

1. Contra does all its work once per frame. With enough shots and enemies on screen it doesn't finish in time, and the next frame's interrupt cuts in while it's still working.
2. When the boss dies, the game switches to the ROM bank with the sound code to silence the sound, then switches back. If the interrupt lands in that moment while the music starts a drum, it switches back to the wrong bank.
3. For the rest of that frame the game looks up enemy code in the wrong place. For the gun turret by the boss door, that sends the CPU into RAM.
4. It runs through RAM as if it were code, past player 2's lives and a random number, until it reaches the buttons being held.
5. The buttons held by both players are the instruction `INC $41,X`, which adds 1 to the game mode. 5 is playing, 6 is the ending.

## In more detail

Frame numbers count from 0 at power-on.

### Getting to the boss (frames 0 to 4,437)

Three things have to be right on arrival:

- **Both players have the spread gun** (picked up on frames 2,140 and 3,264). One shot is five bullets, and each bullet starts its own sound, which costs a lot of time.
- **Player 2 has 26 lives.** That takes three deaths, on frames 1,366, 2,587 and 3,095. The number is run as code later.
- **The boss door is in a low enemy slot.** The game runs its 16 enemy slots from 15 down to 0. The door is in slot 6, so nine slots run before it.

### The long frame (frame 4,590)

A frame is about 29,780 CPU cycles. On this one both players shoot, and the door's death code only runs after all ten bullets and the nine slots before it:

| Cycles after the interrupt | What runs |
|---|---|
| 1,249 | music |
| 4,250 to 18,271 | the ten bullets |
| 22,768 to 29,593 | the enemies in slots 15 to 7 |
| 29,593 | the boss door |
| 29,667 | the call that silences the sound |

### Losing the bank

To silence the sound, the game saves the current bank in `$07ED`, switches to bank 1, clears the six sound slots, and switches back to what `$07ED` says. If the interrupt arrives in between, it still plays the music. When the music starts a drum, that uses `$07ED` too, and it now says bank 1 instead of 0.

The normal routine for playing a sound protects itself against this. The one for silencing it doesn't. The window is 98 cycles wide, and a drum has to start on exactly that frame.

### Into RAM

The addresses of the enemy routines are in bank 0, but bank 1 is still there. For the gun turret, the game reads `$000B` instead of `$8BBF`, so the CPU starts running RAM from `$000B`. Most of what it finds there is harmless. These bytes matter:

| Address | Bytes | Instruction | What it is |
|---|---|---|---|
| `$001A` | `AF 01 00` | `LAX $0001` | the frame counter. Loads X with `$D7` |
| `$0033` | `1A` | `NOP` | player 2's lives, 26 |
| `$0034` | `4C B0 00` | `JMP $00B0` | the random number and the sprite list position |
| `$00F1` | `F6 41` | `INC $41,X` | the buttons on controllers 1 and 2 |
| `$00F5` | `60` | `RTS` | the buttons newly pressed on controller 1 |

- With 25 or 27 lives, that byte would be a longer instruction and swallow the jump after it.
- The random number has to be exactly `$4C`, the opcode for a jump.
- The frame counter has to be `$AF`, or one of three other values that load X the same way.

### The pauses

The random number changes in a loop while the game waits for the next frame, so it depends on how much time was left over in every frame before. The players pause five times during the fight, for 28 frames together. That stops the fight, but the frame counter, the sprite list position and the random number keep going. The total length of the pauses sets the first two, and how it's split up changes the random number.

### The buttons

Controller 1 holds A, B, Select, Start, Down and Left, which is `$F6`. Controller 2 holds B and Right, which is `$41`. Together that's `INC $41,X`. X is `$D7`, and `$41 + $D7` wraps around to `$18`, the game mode. It goes from 5 to 6, and the `RTS` after it returns to the game.

Adding 1 to the game mode is also how the game gets to its ending normally. That's why the ending and credits play in full. It just doesn't clear the old sprites, so the players and a few shots stay on screen. After the credits the game goes on with Stage 2.

## Testing

It reaches the ending and plays through the credits in BizHawk 2.11.1's cores (NesHawk and SubNESHawk) and in Mesen 2.1.1, with the same inputs. The random number is different in the two on nearly every frame, so the inputs were chosen to get through in both.

It depends on exact power-on timing and hasn't been tested on a console.

The inputs were found with my own search tools, so the rerecord count isn't meaningful.

**Full writeup, with the code and every instruction:** [How it works](https://github.com/Cattn/contra-ace/blob/86fa4246aabf47b6f8af6456ec387fa35140bdce/docs/how-it-works.md)
**Movie files, emulator and tests:** [contra-ace](https://github.com/Cattn/contra-ace)
