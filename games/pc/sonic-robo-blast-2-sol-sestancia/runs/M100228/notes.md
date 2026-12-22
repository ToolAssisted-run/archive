***Ain't nothin' like a funky TAS***

Sol Sestancia is a levelpack for Sonic Robo Blast 2 created by Rogerregorroger, where Sonic sneaks into to an island Dr. Eggman has taken over to free its inhabitants and ruin his plans.

# Run Info

- TAS framework: libTAS v1.4.3
- Operating System: Debian GNU/Linux 11 (Bullseye) x86_64
    - Also confirmed to sync on Ubuntu 20.04 LTS (Focal Fossa) x86_64 (and derivatives of both)
- Game Version: [Sonic Robo Blast 2 v2.2.8](https://github.com/STJr/SRB2/releases/tag/SRB2_release_2.2.8)
- Mod Version: [Sol Sestancia 1.5](https://mb.srb2.org/addons/sol-sestancia.116/)
- Movie frame count: 18572 (at 35 FPS)
- Rerecord count: 24860

## Syncing the run

A source code modification was necessary to run Sonic Robo Blast 2 in libTAS. Comment out [line 114 on src/sdl/i_system.c](https://github.com/STJr/SRB2/blob/17ce7d57c3f460b60e3d3073780d830fa5f9788c/src/sdl/i_system.c#L114) (`#define NEWSIGNALHANDLER`). (Note: the `-nofork` command line option found in later versions does the exact same thing as this without any source edits. This is only necessary for old 2.2 versions.)
No fixed RNG seed mods were used for this TAS.

### Settings

- Runtime --> Prevent writing to disk: Disabled (to prevent a common crash)
- Resolution: Using less than 800x600 will not sync, using 1920x1080 is recommended since that is what I used. Use windowed mode.
- Renderer: Either Software or OpenGL can sync, but Software is recommended since people tend to have better luck using that.
- Make sure you have a `~/.srb2` home directory set up, and delete `solstancia.dat` every time before starting the game (to prevent the game from desyncing, due to the lack of a fixed RNG seed mod).

You need to create a file in your `~/.srb2` home directory called autoexec.cfg with the following lines:

```
addfile /path/to/.srb2/addons/VS_SolSest-music.pk3
addfile /path/to/.srb2/addons/VS_SolSest-v1.5.pk3
```

Modify "/path/to" to the path of your `~/.srb2` home directory. This is necessary since 2.2.8 has a bug that causes the `-file` command line argument to tremendously slow down the startup sequence. Using a `autoexec.cfg` file to work around this does not have this effect.

This info is also in the annotations.txt file in the ltm.

# Run Details

This TAS was started in early 2021, and finished in August 2023. This run plays on version 1.5 of Sol Sestancia, which has more claustrophobic level design than newer updates. This made TASing the levelpack more difficult. The 1.5 version of the game also lacks cutscenes, so unfortunately those are not present in this run.

This run makes use of hyperwalls, a bug where running against certain walls gives the player hyperspeed. This is caused by the game using an inaccurate distance function for wall collision (`P_AproxDistance`). It was [patched](https://git.do.srb2.org/STJr/SRB2/-/merge_requests/1232) in Sonic Robo Blast 2 v2.2.9, but that only released after I started this run. I managed to pull it off in Egg Fleet 3.5, Jungle Crash Site, Boot Camp, School Campus, Party Like it's 1959, and RUN.

## Stage by stage comments

### Boot Camp

In Boot Camp, taking the underground route through the caves ended up being faster than the (developer intended) OOB route. See the [route comparison](https://youtu.be/7cyhiE62DLI) video. I avoided the Whirlwind Shield in order to take a quicker route where I grabbed the emerald using a slope jump.

### School Campus

In School Campus, I used Crawla bounces to skip a sizable portion of the stage. Also wow the hyperwall at the start was insane 🤩

### Party Like it's 1959

Taking the developer intended OOB spring helped skip the entire intro to Party Like it's 1959.

### Boot Leggin'
["new way to die just dropped"](https://file.garden/ZuUiCPHqjV5ssvQM/dump/new%20way%20to%20die%20just%20dropped.mp4)

### Science Fair

Fun fact: the music in Science Fair is copyrighted and would normally get picked up by YouTube's Content ID system, but I went so fast (and played many voice lines on top of it) that I managed to avoid the Content ID claim! 🤭

### RUN

In RUN, I beat the previous TAS record by Zenya by over 4 seconds, or 145 frames. I did this through tighter movement, better speed conservation, and using the hyperwall halfway through the stage.

# Special Thanks

- **Rogerregorroger**, for making this fun and creative levelpack
- **grindersky**, for motivating me to finish this and for making the thumbnail
- **CasualPokePlayer**, for fixing the [libTAS savestate crash bug](https://github.com/clementgallet/libTAS/issues/522), which is a big reason why this took so long!
