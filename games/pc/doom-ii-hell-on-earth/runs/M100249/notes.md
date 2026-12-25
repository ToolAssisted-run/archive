This improves the [9:32 TAS](https://toolassisted.run/runs/M100246/) by nine in-game seconds. Thanks to almostmatt1 for [the route suggestions and the idea to smooth the view](https://forum.toolassisted.run/t/2375/3). The MAP09 glide saved eight seconds and the MAP26 changes saved one.

### MAP09 · The Pit

[Zero-Master’s individual-level void glide](https://www.youtube.com/watch?v=GbTDjVXDWro) saves eight seconds here. Plasma clears the Lost Souls in the corridor. The rocket fired on tic 592 puts the player through the outside wall on tic 593. From there the player reaches the exit switch from outside the map on tic 798. The level goes from 30.80 to 22.80 seconds.

### MAP20 · Gotcha!

The new route changes the inventory and enemy positions. I reworked the final fight from tic 901 to restore the exit timing and random index. This stays at 1,047 tics, or 29.91 seconds.

### MAP26 · The Abandoned Mines

The fire input on tic 676 launches a rocket on tic 684. The player teleports and takes 11 points of splash damage on tic 761. Movement resumes on tic 762 instead of waiting through the teleport delay. Activating two sides of the yellow bar on tics 843 and 845 raises it faster. The final door activates on tic 860 and the map ends on tic 873. The time goes from 25.69 to 24.94 seconds, saving one scored second.

### Camera and verification

I used angle transposition to reduce abrupt turns. Where possible, I changed the facing angle and compensated with forward and strafe inputs. I also smoothed turns where the player was airborne or coasting. On MAP29, turn commands of 90 degrees or more dropped from 30 to one, excluding the first tic. The player’s position, momentum, health, armor, ammo, weapon state and random index matched the original 9:23 trace on every gameplay tic. All button bytes are unchanged by the camera pass.

The 22,232-tic demo replayed through all 30 maps in stock DSDA-Doom 0.30.2 at complevel 2 and Chocolate Doom 3.1.1. Both gave 9:23. The recording uses DSDA-Doom’s Smooth Playback at a factor of 3 with music off. The video includes intermissions, the ending and fractions of seconds dropped from each map’s score. It contains rapid movement and flashing lights.

### Authors and tools

I’m ChaseWNorton. I used OpenAI Codex to write and run input searches in an instrumented build of Chocolate Doom 3.1.1 and to implement the camera pass. This builds on the [original 9:42 replay](https://toolassisted.run/runs/M100037/) by almostmatt1 and Zero Master, made with XDRE 2.20 and 2.22a, and the subsequent [9:40](https://toolassisted.run/runs/M100243/) and [9:32](https://toolassisted.run/runs/M100246/) revisions. The earlier work is credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
