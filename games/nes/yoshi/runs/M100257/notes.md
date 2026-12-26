A tool-assisted speedrun of Yoshi (NES), completing all five levels of A-Type through RNG manipulation, optimized stack management, frame-perfect column swaps and strategic control of falling pieces.

## Run Information

- Game: Yoshi (NES)
- Category: A-Type — Full Game
- Version: USA
- TAS time: 2m 54.962s (10,515 frames)
- RTA timing: 2m 53.132s (10,405 frames)
- Emulator: MesenRTA
- Timing: Power-on to the last required input

## Key Optimizations

- RNG manipulation through both initial starting-frame selection and intentional one-frame delays in piece dropping.
- Maintaining high stacks to minimize the distance traveled by falling pieces.
- Frame-perfect column swaps, eliminating unnecessary animation delays.
- Strategic avoidance of egg-hatching animations and other time-consuming actions.
- Exploration of 39 different starting frames to identify favorable piece sequences.
- Event-driven beam search preserving alternative RNG states and stack configurations.
- Global route optimization across all five levels and 200 falling piece pairs, involving 124,434 event-level evaluations.

## Comparison

This run is 42.968 seconds faster than decrazyo's published RTA world record of 3m 36.100s when measured using identical RTA timing rules.

## Research and Verification

The route was developed using a custom automated search solver and verified in MesenRTA from power-on, using controller inputs only, without ROM or RAM modifications.
