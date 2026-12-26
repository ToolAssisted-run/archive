Most of the inputs in this run come from [Akse’s 2:55 Inferno TAS](https://dsdarchive.com/files/demos/doom/43820/ep3x255.zip). I used [A_CyberAttack’s 16.57 E3M1](https://dsdarchive.com/files/demos/doom/121278/e3m1x1657.zip) and [RockyGaming4725’s 18.66 E3M5](https://dsdarchive.com/files/demos/doom/118300/e3m5x1866.zip) to save eight and three seconds respectively on the episode clock. I’m ChaseWNorton. I used OpenAI Codex to rebuild E3M2, adapt the individual demos for continuous play and keep the later maps in sync.

### E3M1 and E3M2

The faster Hell Keep exit leaves us without the shotgun we need in Pandemonium. I changed five inputs near the end of A_CyberAttack’s opener to set up a shotgunner in Slough of Despair. Two pistol hits drop him in our path. We pick up his shotgun on tic 36, take green armor on tic 85 and go for the blue skull.

The first working route took 13.37. A tighter turn on the return and a different approach to the blue door and switch cut 17 tics. E3M2 now ends on tic 451 in 12.89, exactly matching Akse’s split. We leave with 101 health, 100 armor and four shells. The random sequence lines up for Akse’s E3M3 inputs.

### E3M4 through E3M8

I kept Akse’s House of Pain inputs through tic 1,010. Equipping the pistol for RockyGaming4725’s Unholy Cathedral costs three tics but leaves the split at 31 seconds. I changed the end of E3M5 to get the rocket launcher back out and restore the random sequence for Mt. Erebus. Before the camera pass, all inputs on E3M3 and E3M6–E3M8 matched Akse’s demo. Akse credits ClumsyDoomer with editing the E3M7 rocket jump. The source authors are listed for the inputs reused here.

### Tools and playback

I searched inputs with an instrumented Chocolate Doom 3.1.1 build. Akse used GLBoom-Plus and a custom Doom Replay Editor. A_CyberAttack credits Claude assistance. RockyGaming4725 used XDRE-R 2.24. Thanks to almostmatt1 for suggesting angle transposition and smoother playback. The camera pass preserved movement, buttons, inventory and random state across all 5,945 gameplay tics. The video uses DSDA-Doom Smooth Playback at 3, with sound effects and music off.

Stock DSDA-Doom 0.30.2 at complevel 3 recorded all eight finishes. Stock Chocolate Doom 3.1.1 played all 6,310 demo tics and its seven reported intermissions matched. The episode clock sums whole seconds per map. The recording includes fractional seconds, intermissions and the final scoreboard.

`dsda-doom -iwad DOOM.WAD -complevel 3 -noautoload -playdemo e3x244.lmp`
