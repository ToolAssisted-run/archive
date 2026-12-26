## Run information

- Game: Palamedes (Japan)
- System: NES
- Category: Tournament — 3 SET
- TAS time: 4m 51.586s (17,524 frames)
- RTA timing: 4m 53.783s (17,656 frames)
- Timing: Power-on to the last required input
- All four opponents defeated 2–0

## Version choice

The Japanese version starts 459 frames earlier from power-on than the US version, while retaining the same core gameplay mechanics.

## RNG manipulation and optimizations

- The game has 255 possible initial RNG seeds and a deterministic RNG sequence with a period of 32,767 dice rolls.
- The initial seed depends on the starting frame, while knockout timing influences the seed for the next round.
- Natural row pairs consume 12 RNG values, while an attack row consumes 6.
- Shifting an attack by a single frame can change how incoming rows are distributed between the player and the CPU.
- Partial combinations, preserved rows and optimized attack timing reduce unnecessary delays.
- The search optimizes the entire tournament rather than each round independently.
- The final round was improved by 422 frames, requiring only two attacks instead of three.

## Comparison

- Previous TAS by PikachuMan and MarbleousDave: https://tasvideos.org/5104S
- Improvement over the previous TAS using identical RTA timing points: 1m 36.258s.
- Approximately 48.2 seconds faster than KHANanaphone's published RTA world record.

## Research and verification

This TAS was developed using AI-assisted game research and a custom automated search solver with event-driven simulation and beam search.

The final movie was independently verified in MesenRTA, QuickNES and Chimera from power-on, using controller inputs only, without ROM or memory modifications.

No glitches are used. All improvements come from RNG manipulation, optimized dice combinations and precise attack timing.
