## Adventure mode

This movie clears all 76 levels in 18:49.650, measured from PCem power-on through the release of the final confirmation click. The game shows 9:22 and a final score of 2,524,600. Boot, loading, bonus animations and transitions account for much of the difference. The encode includes three extra seconds without input to show the credits.

## Route and credits

The boot and menu sequence was adapted from [QuocQuoc and Dado (DadoYep)’s TASVideos movie 6411M](https://tasvideos.org/6411M). Starting the game four input frames earlier produces a different random seed. All 76 levels were searched independently. This route saves 2:31.49 over that movie using the same power-on timing convention.

Special thanks to the developers whose work made this PCem route search possible.

- [9933fa](https://github.com/9933fa/Zuma-Deluxe-TAS) created ZumaTAS, including the JavaScript simulator and the search algorithms used in versions 1–4.
- [AdamPlatin123](https://github.com/AdamPlatin123/Zuma-Deluxe-TAS) refined the search in versions 4.1–5 by looking ahead to the next level and testing how delaying the last shot could improve the next opening.
- [alula](https://github.com/alula/CircleShootApp) developed CircleShootApp, the decompilation from which the JavaScript simulator’s game logic was ported.

The search used a JavaScript simulation of the retail game and a libTAS Lua script to observe PCem memory. For each decision, the controller restored a savestate and tested mouse timings in PCem. A right-click swap can change the update on which the next left click takes effect, so the two-click sequence was tested separately. The search weighed gap bonuses, chain reactions and the balls left to clear when the progress bar filled. Near the end of each level it also considered how the last shots would affect the next opening.

The final movie contains 1,686 shots and 688 swaps across 112,965 frames at 100 fps, with 46,268 rerecords. The verification video was recorded from power-on without Lua.

## Playback

Use official PCem 17+st-1 and libTAS 1.4.6 on x86-64 Ubuntu 22.04.5, with the [Windows XP PCem configuration](https://tasvideos.org/EmulatorResources/PCem/Windows/Configurations/XP) and 256 MiB of guest RAM. Run the [XP installation movie](https://tasvideos.org/UserFiles/Info/638629741787395345) and then the [Zuma Deluxe installation movie](https://tasvideos.org/UserFiles/Info/638708426875062737) with disk writes enabled. Keep the retail CD mounted and prevent writes during movie playback. No Lua script or savestate is needed.

| File | MD5 |
| --- | --- |
| PCem executable | 3aedf883c08724d869a8c14d86b8d935 |
| Zuma Deluxe.iso | 555803f8872692960cc8585d923c8e61 |
| windowsxp.img after game installation | cf1d16985db82ef4586bc94b980a6395 |
| windowsxp.ga686bx.nvr after game installation | 33f34a50f4eae00de482f00428ecee26 |
