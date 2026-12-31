We beat Flash Man, go through Heat Man's stage backwards and jump straight to the ending of **Rockman 2** in **03:22.666**. This saves **58 frames** (0.965 seconds) over the previous run by cattn and me.

Previous movie — [M100259]

**Flashing lights warning.** The picture breaks up when the ending starts. The staff roll displays normally about 69 seconds after the last input.

## Where did the 58 frames go?

warmCabin asked our little group of blue bombers if the Item-3 ceiling clip could save time in Heat Man's stage. I tried it and checked when the screen started scrolling. Exactly the same frame as before. I checked when it stopped. Same frame again.

Now pause both movies on **frame 10,625** and look at Rockman.

In the old movie he's at the bottom of the ladder. In this one he's already above the enemy on the upper platform. By the time he walks off the ledge, he's **52 frames ahead**.

## Flash Man

We beat Flash Man first to get Item-3. I used the opening from the full-game TAS warmCabin and I have been working on.

In the previous movie I take a hit two frames before Flash Man dies. This time I jump out of the way and finish with 20 HP instead of 16. All 14 shots still hit on exactly the same frames, including the last one on frame 5,385.

## Heat Man, backwards

Added some slight stylistic tweaks. When I reach the ladder by the disappearing blocks, I climb back up. With the right timing, the game loses track of the left edge of the stage. That lets me go all the way back past the starting point, where parts of the Mecha Dragon from Wily 1 turn up. 

### The ceiling clip · 52 frames

I close the weapon menu earlier. On frame 10,320 I fire Item-3 from the ladder and jump through the ceiling. The music and the disappearing blocks still line up with the room transition.

When the scroll ends, Rockman's Y position is `$3B` instead of `$E4`. I can skip both Item-3 placements the old movie needed to get up there and clear the enemy in one jump.

### The lava · 3 frames

I changed both Item-3 throws from Left+B to Right+B. I can now jump six frames after each throw instead of nine.

Why only three frames for two jumps? The throws are still 93 frames apart. The first jump moves three frames earlier, and the second one keeps that lead.

### The turnaround · 3 frames

Once I'm past the start of the stage, I turn right briefly and head left again. I shortened that turn from five frames to three. Counting from the camera wrap, the Mecha Dragon parts now appear after five frames instead of eight.

My favourite Item-3 is the one I fire on frame 11,837. It finally catches the wall on frame 12,171. Eight frames later it runs out of energy on the very frame I get hit. On the next frame, cattn's two-controller finish sends us straight to the ending.

## Frame comparison

I counted both movies from frame 1. The original submission counts from 0. The lead is cumulative.

| Event | M100259 | This movie | Lead |
| --- | ---: | ---: | ---: |
| Flash Man defeated | 5,385 | 5,385 | 0 |
| Upward scroll starts | 10,499 | 10,499 | 0 |
| Scroll ends | 10,625 | 10,625 | 0 |
| Walk off the upper ledge | 10,749 | 10,697 | 52 |
| Enter screen `$05` going left | 11,068 | 11,013 | 55 |
| Camera wraps | 12,110 | 12,055 | 55 |
| Mecha Dragon parts appear | 12,118 | 12,060 | 58 |
| Rockman takes damage | 12,237 | 12,179 | 58 |
| Last input | 12,238 | 12,180 | 58 |

## Showtime

Once I had the movie down to 12,180 frames, I went back and moved five Buster shots around, played with the weapon menu cursor and gave Rockman a little dance by the ladder.

Step through frames 10,171 to 10,180 and you'll see him alternate between two spots exactly two pixels apart. By frame 10,220 he's back where he was before the dance, down to the subpixel.

I changed 59 frames and saved precisely zero. I'm keeping all 59.

## Authors and acknowledgements

- **Shinryuu** — I tested the clip, optimized the return through Heat Man and put the movie together. The Buster shots, menu movement and ladder dance are my handiwork. If you reuse that sequence, I'd appreciate a credit for the choreography.
- **warmCabin** found the movement and subpixel improvements in Flash Man's stage and suggested trying the Item-3 ceiling clip here.
- **cattn** discovered the Heat Man setup that lets us use arbitrary code execution (ACE) to jump straight to the ending. That's why I've credited him as a co-author. We reach his Mecha Dragon setup 58 frames earlier. The last 13 frames of input match the previous movie on both controllers.

Thanks to **Bisqwit**, **FinalFighter** and **pirohiko** for the earlier research credited in [cattn's write-up](https://toolassisted.run/runs/M100259/). The opening of that movie drew on [my earlier full-game TAS](https://tasvideos.org/4410M).

## Playback

- **Emulator** — BizHawk 2.11.1 (NesHawk)
- **Game** — Rockman 2 - Dr. Wily no Nazo (Japan), NTSC
- **Start** — Power-on with two standard controllers
- **Movie length** — 12,180 input frames

Leave both controllers neutral after the last input. Playback was checked through the staff roll and the final CAPCOM screen. I haven't tested this revision on an NES console.

I used automated input searches to test jump heights, Item-3 placements and timing. The 235 rerecords in the BK2 only cover the hand-editing pass.

— Shinryuu
