This run beats the Stage 1 boss and jumps straight to the ending. It uses two players, the 30-life code and only controller input, starting from power-on.

## How it works

1. Contra does all its work once per frame. With enough shots and enemies on screen it doesn't finish in time, and the next frame's interrupt cuts in while it's still working.
2. When the boss dies, the game switches to the ROM bank with the sound code to silence the sound, then switches back. If the interrupt lands in that moment while the music starts a drum, it switches back to the wrong bank.
3. For the rest of that frame the game looks up enemy code in the wrong place. For the gun turret by the boss door, that sends the CPU into RAM.
4. It runs through RAM as if it were code, past player 2's lives and a random number, until it reaches the buttons being held.
5. The buttons held by both players are the instruction `INC $41,X`, which adds 1 to the game mode. 5 is playing, 6 is the ending.

That's why player 2 dies three times on the way: the 26 lives left are run as code, and most other numbers break it. The pauses during the boss fight line up the frame counter and the random number.

A few sprites from the fight stay on screen during the ending. The credits play in full, and then the game goes on with Stage 2.

## Testing

It reaches the ending and plays through the credits in BizHawk 2.11.1's cores (NesHawk and SubNESHawk) and in Mesen 2.1.1, with the same inputs. It depends on exact power-on timing and hasn't been tested on a console.

The inputs were found with my own search tools, so the rerecord count isn't meaningful. 

**Full writeup, with the code and addresses:** [How it works](https://github.com/Cattn/contra-ace/blob/86fa4246aabf47b6f8af6456ec387fa35140bdce/docs/how-it-works.md)
**Movie files, emulator and tests:** [contra-ace](https://github.com/Cattn/contra-ace)
