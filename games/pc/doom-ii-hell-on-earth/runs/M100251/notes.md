almostmatt1 and Zero Master built the [original 9:42 TAS](https://toolassisted.run/runs/M100037/). Most of the inputs in this run come from their replay. ChaseWNorton used OpenAI Codex to search for improvements and keep the later maps in sync.

This improves the [9:21 TAS](https://toolassisted.run/runs/M100250/) by two in-game seconds. One comes from The Courtyard and one from The Citadel. The trick that made the first second possible was finishing MAP17 three tics later.

### MAP17 and MAP18 · Tenements and The Courtyard

I changed the last turn and chaingun timing on MAP17. It takes 1,468 tics instead of 1,465, both worth 41 seconds. That changes when the zombieman checks for the player on MAP18.

I still shoot the first door on tic 15, this time from much closer. The zombieman starts walking on tic 23 instead of 32. At the locked exit, a single pistol hit on tic 203 leaves him alive with 10 health. He blocks the sideways movement as I build speed against the diagonal wall. This gets me through the door on tic 206 instead of 223. I cross the exit on 209 instead of 226. One more tic would have cost the second.

### MAP19 · The Citadel

I changed the weapon switches and shots to draw a Lost Soul through the west door. The door fully closes on tic 411. The Lost Soul opens it from the far side on tic 458 while I’m riding the lift. Coming back with the red key, I pass through on tic 612 instead of 642. I adjusted the wall run, final glide and punch timing to keep MAP20 in sync. The split drops from 892 to 862 tics, or 25 to 24 whole seconds.

All other map times match the 9:21. That saves 44 gameplay tics overall. The replay contains 20,400 gameplay tics and 22,112 demo tics including intermissions.

### Camera and playback

Thanks to almostmatt1 for [the route and camera suggestions](https://forum.toolassisted.run/t/2375/3). I used angle transposition to reduce abrupt turns. The camera pass preserved the button inputs and matched the unsmoothed 9:19 on position, momentum, health, armor, ammo, weapon state and random index on every gameplay tic. The recording also uses DSDA-Doom’s Smooth Playback at a factor of 3 with music off. The video includes intermissions, the ending and the fractional seconds dropped from each map’s score.

Stock DSDA-Doom 0.30.2 at complevel 2 and Chocolate Doom 3.1.1 both finished all 30 maps in 9:19 with the same individual level times.

### Authors and tools

I’m ChaseWNorton. I used OpenAI Codex to write and run input searches in an instrumented build of Chocolate Doom 3.1.1 and to smooth the camera. This builds on the [original 9:42 TAS](https://toolassisted.run/runs/M100037/) by almostmatt1 and Zero Master, made with XDRE 2.20 and 2.22a, and the subsequent [9:40](https://toolassisted.run/runs/M100243/), [9:32](https://toolassisted.run/runs/M100246/), [9:23](https://toolassisted.run/runs/M100249/) and [9:21](https://toolassisted.run/runs/M100250/) revisions. The earlier work is credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
