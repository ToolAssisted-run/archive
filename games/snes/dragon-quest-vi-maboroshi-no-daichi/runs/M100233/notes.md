This run reaches "The End" by making the game execute save data as code. It branches from Eiki's TAS at frame 294,510 (1:21:40), during the first job change at Dharma Temple.

## Goal and timing

- Game: Dragon Quest VI: Maboroshi no Daichi (Super Famicom, Japan)
- Final input: frame 440,526 (2:02:10.03 from power-on)
- "The End" appears: frame 440,735 (2:02:13.5)

BizHawk pauses when the movie ends at its last input. **Unpause it to see "The End".**

## How the glitch works

1. Chamoro casts Parupunte (random effect) and gets the "mysterious fog".
2. Barbara uses a fire breath attack on the same turn, and the game crashes.
3. Execution runs into the save data at `33:721E`, inside Adventure Log 2.

The crash depends on the location. It only happened where the 16-bit value at `7F:57BE` was not zero, so the final battle takes place in the Dream Cave (Yumemi no Doukutsu).

## Avoiding uninitialized save memory

The last 73 bytes of Adventure Log 2 are never written by the game, so a route that executes them depends on unknown values. This run jumps out before reaching them.

The jump is made from the job battle counts of the 12th party member, a Slime:

| Job | Count | Byte |
|---|---|---|
| Fighter | 130 | `82` |
| Mage | 13 | `0D` |
| Priest | 7 | `07` |

`82 0D 07` is `BRL $7934`, which lands in Adventure Log 3 just before the hero's items. His first four items, all unequipped, are the second jump:

| Item | Byte |
|---|---|
| Iron breastplate (Tetsu no Muneate) | `5C` |
| Bronze Knife | `04` |
| Antidotal Herb | `D2` |
| Sharp Bone (Togatta Hone) | `09` |

`5C 04 D2 09` is `JML $09D204`, which leads to "The End".

I replayed the final battle with the unwritten bytes of all three logs replaced by zeros, `FF` and random values. It reached "The End" in all 21 tests, including one with the original data. This has not been tested on real hardware.

## Route after the branch

| Frame | Section |
|---|---|
| 294,510 | Chamoro and Barbara change jobs |
| 297,009 | Recruit 1 Lips, 3 Furrats and 3 Slimes to fill 12 slots |
| 311,188 | Battles for the Slime's job counts |
| 431,659 | Save to Logs 2 and 3 at the Torukka church |
| 439,790 | Final battle |

## Optimization notes

- The "no spells" tactic saves about 77 frames per battle by removing most command input.
- Recruiting is done mainly on hills. The encounter counter drops about 2.5 per step there, compared with 1.0 on grass.
- Encounters and recruits are RNG-manipulated by delaying inputs.

## Possible improvements

- A different jump target that needs fewer than 130 Fighter battles
- Fighting the final battle on a lower floor of the Underground Castle, where the crash also works

## Credits

- **Eiki**: all inputs up to frame 294,510
--https://tasvideos.org/8481S
- **Ooooiwocha**: the route after that, with inputs made with the help of Claude (Anthropic's AI)

The rerecord count in the movie (755,945) is carried over from Eiki's file and does not include the new section.
