Metroid is made to load and run a completely different game, Night Swarm (a small space shooter written for this), using only the two controllers from power-on. This is a showcase, not a race.

**This run was made with AI (Claude), including the game and its bot player.**

## How it works

- Password: `w7KFfH I479sQ / QS259I 1knD3n`
- The password makes the game run off into a bad jump. With the right buttons held on both controllers after Start, the jump lands in the decoded password data in cartridge RAM, and the game runs it as code.
- That code is a tiny loader. It reads one byte per frame from controller 1 and builds a second loader, which then reads one byte per frame from both controllers combined.
- The second stage brings in a paged loader, which fills memory from $7000 up with Night Swarm (1,534 bytes sent). The garbled, silent screen is this loading.
- The game then runs using Metroid's own interrupt for its frame timing. The rest of the movie is Night Swarm being played.
- No Left+Right or Up+Down is used, but the buttons change on every frame during loading, so it needs a tool to play it.

## What was checked

- FCEUX 2.1.4a: the movie plays from power-on to its last frame, with the same picture and score as the video at the five points compared.
- BizHawk NES core: the same input without the first blank frame. The video was recorded from this core.
- Not tried on a real NES.

## Credit

FinleyTegu's Rambo (NES) project did a password plus controller-fed program first: https://github.com/FinleyTegu/nes-rambo-ace

A related run that warps to the credits: https://toolassisted.run/runs/M100273/
