## Movie information

- Game: Loopz (NES)
- Category: Game A — 25 Loopz
- Time: 1:09.219 (4,160 frames)
- Timing: Power-on to the last required input
- Completed loops: 25
- Total piece placements: 73

## Key optimizations

**RNG manipulation**

The timing of piece placement influences the next piece and its orientation. This mechanic was exploited to obtain favorable piece sequences and minimize the number of placements required.

**Avoiding board-clear delays**

Keeping one unused piece on the board prevents the 110-frame delay associated with clearing the entire playing field.

**Simultaneous loop construction**

Building multiple loops simultaneously allows more efficient use of incoming pieces and creates additional opportunities for optimization.

**Piece efficiency**

- 14 loops completed using two pieces each.
- 11 loops completed using four pieces each.
- One additional piece retained on the board.
- 73 piece placements in total.

## RTA applicability

Simultaneous loop construction and avoiding board-clear delays are both practical strategies for real-time speedrunners.

However, reproducing the entire TAS is effectively impossible for a human player due to precise RNG manipulation, complex planning, and near-perfect execution.

## Development and verification

This movie was developed through extensive AI-assisted research, automated input exploration, RNG analysis, and optimization using a custom search solver.

AI assistance played a major role in reverse engineering, strategy development, and input optimization.

The final movie was successfully reproduced from power-on in both MesenRTA and Chimera using only standard controller inputs, without ROM or RAM modifications.

The movie ends on the last required input, with no unnecessary trailing frames.
