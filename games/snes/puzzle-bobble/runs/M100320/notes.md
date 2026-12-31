# Puzzle Bobble ACE TAS by izumi, with help from Generative AI

This TAS is the ultimate result of human and AI collaboration. These first set of comments are human written.

A while ago, I picked my notes, with everything I learned about this game, and fed them to Claude, who completely disassembled the game at an incredibly fast pace. I then started a [disassembly](https://github.com/IzumiHsieh/puzzle-bobble-snes-disasm) project and kept telling Claude to look at different parts of gameplay and comment its findings in the repo. A lot of the game is reverse engineered now. When I started, I had little hope of finding ACE, but pretty soon something interesting came up.

It all started when around 60% of the game was disassembled, and Claude figured out on its own the code to enable computer autoplay in survival (challenge record) mode. It quickly flagged the functions, noticing that the procedure could cause two functions sharing the same stack, named it the "stack overlap glitch", tested it in the ROM, and confirmed abnormal stack growth. After that, Anthropic's safeguards kicked in, and Claude refused to work on the project.

Before it stopped working, I realized it had looked at the code for the tutorial demo. So, in another chat I asked it to document the demo and it showed an unused input recorder. I then took all the analysis to Kimi that confirmed the possibility of an exploit by triggering the demo's unused recorder with the stack growth from the glitch.

It took me a lot of work, because the AI couldn't figure out all the mechanics of the glitch on its own. I had to read the disassembly and ask Claude and Kimi for details on the glitch until I could understand it myself. After the analysis, it was confirmed that even though there is stack overlap, it's harmless, as the functions' stack never share data with one another. What makes the glitch dangerous is the reuse of the array that marks nodes as visited in two separate flood-fill algorithms. Because of this, Kimi then renamed the glitch "izumi's dance", because it involves turning autoplay on and off, and two separate DFS algorithms "dancing" on an array making the stack grow. Then, I kept the name as "Dance glitch".

To understand why it happens, we need to look at the game's disassembly. Each player is a separate state machine who changes states depending on what's happening in the game. When your shot is confirmed, the game runs a Depth-First Search (DFS) scan on the empty cells of the board to find all colors reachable from the bottom to determine which balls you can roll for your next shot. This scan is computationally heavy, as typical boards will have many empty cells, so the programmers added a cap of roughly 96 visits per frame.

Because of this, the colormask scan runs around 96 visits in a frame, stops, then runs another 96 until it finishes. If you're familiar with DFS, what makes the stack stop growing is an array that keeps track of which nodes it already visited. That makes nodes stop being pushed to the stack, or at least, stop pushing its neighbors.

Meanwhile, the CPU player has a planner to score the possible shots in the board, and it runs another DFS, to find out which bubbles are going to pop if it shoots a ball. This DFS also uses the visited array, it's the same resource for all flood-fills the game runs. The key oversight is that the computer autoplay code, only available, in survival mode, is faulty. When you turn it off, instead of killing the CPU state machine completely, it just suspends it, and that creates a nasty race condition.

The planner works like this: it first scans shots for angles 4 to 123 (angle 124 is possible to shoot, but the computer ignores it, for some reason), and this scan produces all cells the ball will hit. In the next phase the planner runs, for each hittable cell, a DFS on the board to find how many colors will pop. This DFS clears the visited array and occupies marked cells, leaving all unoccupied cells unvisited. Unlike the colormask DFS, this search always finishes in one frame.

Because of this, if the planner and the colormask scan run at the same time, which is possible via the dance glitch, the colormask DFS is messed up. The planner always runs first, leaving all unoccupied cells unvisited, and when the colormask search runs, it can put cells that were already visited in the stack again. If a particular board has many hittable cells, this will happen over SEVERAL FRAMES, making the stack grow larger and larger.

Claude's initial analysis before being killed by Anthropic safeguards was to search for boards with many hittable cells. It found 29, then ran the glitch, and the stack grew a lot, but not enough to corrupt memory in a meaningful way, so it just cheated by editing RAM to see what happened.

The demo code is important because it has an unused code (probably a development leftover) that reads inputs from the player and writes them to a buffer. More importantly, that write is NOT BOUNDS CHECKED. So, if we could trigger it, we have a way to write input data to anywhere in memory, so we could write a payload and get ACE.

After looking at this, I thought this vulnerability was promising, but was discouraged by Claude's analysis, since he had to cheat to get corruption. However, I decided to dig further, I told Claude to write a simulator for the dance glitch with a board, and managed to get around Anthropic's safeguards by telling it to search for boards maximizing the stack descent instead of the hittable spots. Later analysis proved that this simulator was faulty, as we will soon see, but the important thing is that it proved what I wanted. The quality of the hittable spots in the board was more important than the quantity, and there were boards that could grow into sensitive memory regions!

With the positive results of the search, Anthropic's safeguards kicked in again and Claude refused to help. Then I went to Kimi. Kimi modified Claude's simulated annealing approach to find boards that could corrupt the stack with the right value. All of this was done with P1 stack, that Claude later found out was much harder to do than P2. Kimi's search gave me a board where the Dance glitch could reach the demo addresses, but two problems arose:

1. The results did not match. We later figured out that we need to run the planner enumeration in the board before the shot, and the colormask scan in the board after. The simulator did both things in the board after the shot, so it was wrong.
2. The game kept resetting after corrupting the stack frame.

I then pasted Kimi's board into Claude. Even though it did not work, Claude managed to modify it to one that did by working with the emulator directly. Surprisingly, Anthropic's safeguards did not kick in from here on. I think since I provided the board directly to Claude, it thought the exploit was common knowledge, and not me trying to find it.

Anyway, Claude figured out the mistake in the simulation and fixed the code. It also found that the "reset" was not real at all. It was just the corruption making the game think the demo was in place and running the demo timeout code, warping back to the title screen. The fix was simple: simply pause the game at the right frame, the demo variables are corrupted before the demo timeout code can run because of the pause, and the input recorder gets armed.

After fixing points 1 and 2, it was finally proven that ACE was possible. From that point on, the "singularity" moment kicked in and Claude did the run entirely on its own. I have no idea what it did, it looks like it simulated the entire game, running a simulated annealing search to find workable boards in few shots, and even figured out on its own that it was better to use the P2 stack, and also figured out a strategy to keep the CPU planner advancing between shots to not waste time on the run.

Anyway, below are the notes written by the AI.

# Puzzle Bobble (Japan): power-on to credits in four shots

This run goes from power-on to the ending of the SNES version of Puzzle Bobble in 980 frames (about 16.3 seconds) of input. It fires four balls in survival mode, overflows a stack, and turns on a leftover input recorder that the game never uses. The recorder writes a program into memory from button presses, and the game then runs it. The program marks the round as cleared, and the game plays its own ending.

## Details

- **ROM:** Puzzle Bobble (Japan), SHA-1 `918C7B5BF263001CC4BFC53B4A42DAC1FD4F897A`
- **Emulator:** Chimera, Mesen core (commit 5b00ed2), default settings, gamepads in both ports
- **Goal:** reach the ending as fast as possible
- Uses memory corruption and arbitrary code execution
- Uses both controllers, and presses opposite directions together in the payload

The last input is on frame 979, counting from 0. The ending needs no further input. The input was also tested with the power-on RAM set to all zeros, to all ones and to two other random seeds, and it reached the ending every time.

## Overview

| Frame | What happens |
|---|---|
| 164–275 | The logo is skipped, the game is started with controller 2, and survival mode is chosen |
| 577, 626, 671, 712 | The four balls leave the launcher |
| 734 | The fourth ball has landed, and the game starts its color scan |
| 738–741 | The game is paused with the scan half finished |
| 741–754 | The stack grows down to `$0A39`. Start is pressed on the last of these frames |
| 754–977 | Controller 2 "records" the program into `$000D–$038C` |
| 979 | The program runs, and Start ends the pause |
| 980 | The round counts as cleared, and the ending follows |

## The Dance glitch

After every shot, the game scans the board to see which colors can still be reached, because the next ball must have one of those colors. The scan is a recursive flood fill through the empty cells. It would take too long for one frame, so after 96 steps it stops, leaves its stack where it is, and continues on the next frame. Each player has a private stack for this, outside the normal one.

A "visited" table stops the scan from entering the same cell twice. The computer player's planner uses the same table: to rate a possible shot, it runs a different flood fill, and it clears the table first. Normally that is harmless, because the planner stops while a ball is being resolved.

Survival mode has a hidden autoplay code, typed while paused: Up, Left, Down, X, Y, B, A. It can start the planner at a moment when it should not be running. If the planner is rating shots while a scan is suspended, this happens on every frame:

1. The planner clears the visited table and rates one landing cell.
2. The scan continues from where it stopped, finds every cell unvisited again, and goes deeper.

The scan never gets to unwind, so its stack keeps growing downward, by about 30 levels per frame in this run. The planner rates one landing cell per frame, so the number of cells on its list limits how deep the stack can go.

## Why player 2: how the stack is laid out

Every level of the recursion pushes three words, 6 bytes in total. Columns are counted in half cells, so neighbors on the same row are 2 apart. For level n, counting from 0:

```
base - 1 - 6n   column          (normally 0 to 14; -1 and 15 are the side walls)
base - 3 - 6n   row             (0 at the top)
base - 5 - 6n   return address  ($D738, $D745, $D752, ...)
```

The base is `$1BFF` for player 1 and `$13FF` for player 2. Starting the game with controller 2 makes the lone player use player 2's stack, and that helps in two ways.

**It is much closer to the target.** The variables to corrupt are around `$0A6E`. Player 1 needs 750 levels to get there. Player 2 needs 409.

**Each variable gets a different kind of value.** The two bases are `$800` bytes apart, and that is not a multiple of 6. A variable that would receive a row from player 1's stack receives a column from player 2's:

| Variable | Address | As player 1 | As player 2 | Value in this run |
|---|---|---|---|---|
| `wDemoMode` | `$0A6E` | row, level 749 | column, level 408 | **10** |
| `wStartHeld` | `$0A72` | return address, level 748 | row, level 407 | 10 |
| `wDemoRecord` | `$0A86` | row, level 745 | column, level 404 | **2** |
| `wDemoInputPtr` | `$0A94` (P1), `$0A96` (P2) | column, level 743 | row, level 401 | **9** |

The important one is `wDemoRecord`, which must be exactly 2. As player 1 this has to be a row, so the scan must pass through the third row from the top at just the right depth. The board starts with five full rows, so that takes many shots to open up. As player 2 it is a column, and the scan crosses column 2 all the time.

This is the relevant part of the stack on the frame of the glitch:

```
level  column        row           return address
401    $0A98 =  1    $0A96 =  9    $0A94 = $D76C    row    -> wDemoInputPtr (P2)
402    $0A92 = -1    $0A90 =  9    $0A8E = $D738    column -> wDemoInputPrev (P2)
403    $0A8C =  0    $0A8A = 10    $0A88 = $D779    row    -> wDemoInputTimer (P2)
404    $0A86 =  2    $0A84 = 10    $0A82 = $D745    column -> wDemoRecord
405    $0A80 =  4    $0A7E = 10    $0A7C = $D745
406    $0A7A =  6    $0A78 = 10    $0A76 = $D745
407    $0A74 =  8    $0A72 = 10    $0A70 = $D745    row    -> wStartHeld
408    $0A6E = 10    $0A6C = 10    $0A6A = $D745    column -> wDemoMode
```

It can be read as a path. The scan moves left along row 9 until it hits the wall at column -1, steps down to row 10, and then runs right along that row: 0, 2, 4, 6, 8, 10. The second cell of that run becomes `wDemoRecord`, and the sixth becomes `wDemoMode`.

## The recorder

The game has demos that play back recorded input. The routine that plays them can also record, but nothing in the game turns that on. With `wDemoMode` at 2 or more and `wDemoRecord` at 2, it writes a 4-byte entry every time the player's buttons change, and moves its pointer up by 4:

```
+0  number of frames the buttons were held (16 bits)
+2  the buttons that were held             (16 bits)
```

The pointer is never checked against the size of the buffer, so the recorder keeps writing upward through memory for as long as the buttons keep changing.

`wDemoInputPtr` starts at 9. The "previous buttons" word was also overwritten by the stack (`$FFFF`), so the first entry is written at once and contains garbage. The payload starts with the second entry, at `$000D`.

**Pressing Start on the exact frame.** A demo ends when `wDemoMode` and `wStartHeld` are both nonzero. Both now are, so the game would go back to the title screen at the end of that same frame. Pressing Start on that frame pauses the game before it reaches the check. The recorder runs even while paused, so the whole payload is entered on the pause screen.

## Getting to the glitch in four shots

### Building the planner's list from several boards

The planner first tests 120 angles, one per frame, and lists every landing cell it finds. Then it rates the cells, one per frame. Two details make this cheap:

- If autoplay is off when a shot ends, the planner is not reset. It keeps its place, so one list can be built from several boards.
- The planner keeps running while the game is paused.

Autoplay is therefore switched on while each ball is in the air, and off again just before the shot ends. All four balls are fired at the same angle (54), so no time is spent aiming between shots. They stack up diagonally, and each one gives the planner new landing cells to find. The four shots cover 38, 34, 30 and 18 of the tests, exactly 120. The list ends up with 17 cells, and 14 are used. The autoplay code works with one button per frame, so each switch takes 9 frames.

The board when the fourth ball has landed:

```
1 7 3 1 1 5 7 5    row 0
 2 3 7 8 5 2 7
2 5 3 5 5 3 6 7
 3 4 3 6 5 4 4
3 7 7 7 1 8 3 3    row 4
 . 1 . . . . .     row 5, first ball
. . 8 . . . . .    row 6, second ball
 . . 7 . . . .     row 7, third ball
. . 3 . . . . .    row 8, fourth ball
 . . . . . . .
```

To rate a cell, the planner places a ball there and then empties the cell, even if it already held a ball. The cells of the four fired balls are on its list, so all four balls disappear during the glitch.

### The search

The final board and the way to reach it were found by a single search. There was no target board: the search looked for a sequence of shots, and the board is simply where the best sequence ends.

The algorithm is simulated annealing. A candidate consists of:

- the starting board, chosen by the frame on which survival mode is selected
- the number of shots and the angle of each one
- when the planner is on during each shot
- how many frames the last scan runs before the pause, and when it resumes

Each step makes one random change: move an angle, add or remove a shot, change the planner timing, or switch to another starting board. A C model then plays the candidate. It uses the ROM's own shot table for landing cells and flight times, pops and drops balls, builds the planner's list, and simulates the stack level by level. The score is:

```
  depth reached
+ partial credit for wDemoRecord near 2, a usable wDemoMode and a usable wDemoInputPtr
+ a bonus when all of them are right
- weight * total frames
```

Better candidates are always kept. Worse ones are kept with a probability that shrinks as the "temperature" falls from 30 to about 1 over 60,000 steps. Then the search restarts from a random candidate. The best results were replayed on the real ROM and ranked by their true frame count.

Two conditions are less obvious:

- The planner's own variables are just above the target. If the stack reached them on an earlier frame, the planner would stop. The last frame therefore has to jump over everything at once: in this run it goes from 379 levels to 418.
- `wDemoInputPtr` must leave a remainder of 1 when divided by 4, so that the free button bytes line up with the payload's instructions.

The search covered mostly 2 to 5 shots, from the first 40 starting boards. It is not proven optimal, but the later searches kept returning to this same family of routes.

## The payload

### How the CPU ends up executing input

The SNES CPU is a 65C816. It has a 24-bit address space and no memory protection, so it runs whatever bytes the program counter points to, in ROM or in RAM. The first 8 KB of work RAM also appear at `$0000–$1FFF` in bank `$00`, so input stored there can be executed directly.

On every frame, the game's display update checks a 3-byte pointer at `$038C`. If its low word is not zero, the game jumps through it (`JML [$038C]`). The recorder starts near the bottom of memory and moves up 4 bytes per entry, so it can reach this pointer. The last entry writes `$A8` there, which makes the game call `$00:00A8`.

Reaching `$038C` takes 224 entries. The buttons can change only once per frame, so this walk takes at least 224 frames, and in this run it takes exactly that. The program is hidden inside the walk, and adds no frames of its own.

### What an entry can hold

When every entry is held for one frame, its bytes are `01 00 LL HH`:

- `LL` can only be `$00`, `$10`, `$20` … `$F0`, because the pad has 12 buttons and not 16.
- `HH` is almost free: B, Y, Select, Start and the d-pad. Bit 4 is Start, which would end the pause, so it always has to be 0.

So there is about one useful byte in every four. The first 38 entries hold the 38 bytes of the program in `HH`. The loader comes after them, at `$00A8`.

### Stage 1: the loader

The loader packs those bytes together and jumps to the result. Each instruction starts at an `HH` byte, uses the `01 00` that follows as its operand, and then branches over the rest. After a one-byte instruction, the same `01 00` runs as `ORA ($00,X)`, which does no harm here.

When it starts, A already holds its own address, `$00A8`, because the game has just loaded the pointer.

```
$00A8  A8          TAY             ; destination = $00A8
$00B8  AA          TAX             ; source      = $00A8
$00C0  A9 01 00    LDA #$0001      ; loop: copy 2 bytes, downward
$00C8  44 01 00    MVP             ;   (HH, and LL which is overwritten next time)
$00D0  CA          DEX             ; X moves down 4 in total
$00D8  CA          DEX
$00E0  C8          INY             ; Y moves down 1 in total
$00EC  E0 01 00    CPX #$0001
$00EF  B0 CF       BCS $00C0       ; until X = 0
$00F3  80 8D       BRA $0082       ; run the program
```

(The connecting `BRA` and `ORA` instructions are left out.)

### Stage 2: the program

Eight of the program's bytes need bit 4, so they are stored without it. The program puts it back before running them. Controller 1 holds Start and R at that moment, so its button word is `$1010`, and each `TSB` sets bit 4 in two neighboring bytes.

```
$0082  AD 02 01     LDA $0102       ; controller 1: $1010
$0085  04 8A        TSB $8A         ; patch the instruction at $008A
$0087  EA           NOP
$0088  04 8D        TSB $8D         ; patch $008D
$008A  9E BE 0A     STZ $0ABE,X     ; computer player off for player 2      (X = 0)
$008D  9D 92 09     STA $0992,X     ; wStage = 4112
$0090  04 A1        TSB $A1         ; patch the address of the JSL
$0092  04 A4        TSB $A4         ; patch the JML
$0094  CE 8E 09     DEC $098E       ; wClearTimer = -1: round cleared
$0097  8E 8C 03     STX $038C       ; remove the pointer, so this runs only once
$009A  8E 6E 0A     STX $0A6E       ; wDemoMode = 0: demo and recorder off
$009D  8E 48 0A     STX $0A48       ; wSurvival = 0: normal round rules
$00A0  22 BB B8 85  JSL $85B8BB     ; QueueSound: stop the survival music
$00A4  5C 97 AF 8F  JML $8FAF97     ; check settings and records, then return
```

The `TSB` patches also have to work in pairs of bytes, so two instructions became their indexed forms. `STX $0ABE` turned into `STZ $0ABE,X`, and `STA $0992` into `STA $0992,X`. With X = 0 they do the same thing.

### What starts the credits

The program does not jump to the ending. It sets up the state the game has after the last round is cleared, and lets the game carry on:

1. Start is pressed on the frame the program runs, which ends the pause. It has to be a real press, because the game also uses it to unmute the sound.
2. The main loop sees a negative `wClearTimer` and ends the round as cleared.
3. The game adds 1 to the stage number and compares it with 101. It has 100 rounds, so anything from 101 up leads to the ending. 4,112 works as well as 100, and that value is already in the CPU.
4. The game plays the ending, the credits and the records page by itself.

The last two calls are there for a clean result. Without the first, the survival music keeps playing over the ending. The second is needed because the stack also passed over the saved settings and records. It is the same check the game runs at power-on.

One quiet sound effect, about 8 seconds into the ending, does not play in this run. The game sends the command for it, but the sound chip does not respond.

## Possible improvements

- The walk to `$038C` is 224 frames, and every one of them is used. Only a jump that the recorder can reach sooner would shorten it.
- 577 frames pass before the first ball can be fired: the logo, loading, menus and the READY sign.
- About 175 frames pass from the first shot to the glitch. A wider route search might still save a few.

## Credits

- [izumi's disassembly](https://github.com/IzumiHsieh/puzzle-bobble-snes-disasm): documentation of the Dance glitch and of the game code this run is built on
- Claude (Anthropic): route search, payload and input conversion
- Kimi: doing stuff that Claude didn't want to do (this part was written by izumi lol)
