# Airborne Ranger (DOS) "all missions" in 40:10.33 (168931 frames)

## The facts

- **Game:** Airborne Ranger (MicroProse, 1988), version 441.01, installed in `C:\AIRBORNE`
  on a hard-disk image (`airborne.hdd`, SHA1 `c8037ce35efb98a68402c2c690f6354082247c63`), with a key disk in A:
  (`keydisk.img`, SHA1 `7dd46f6a34707b5729408ab923387492a4d57220`, a 360 KB image made for the purpose: the game's
  copy check reads it, so the movie needs it).
- **Emulator:** Chimera's DOSBox-X core (chimera-core-dosbox-x), in its native build `oracle-run` (built
  2026-12-09), with a `badsector` option added to DOSBox-X (`[dosbox] badsector`, the core's setting `badSector =
  0:26:0:1:10;0:27:0:1:10`): the key disk's sector 1 on tracks 38 and 39 answers a read with error 10h, which is what
  the game's key-disk check asks for. The published core (8d0134d2, 2026-12-13, DOSBox-X 2026.12.01) has no such
  setting yet: played there, the movie stays in sync through the front end (the game's memory equals the oracle's at
  frame 1330) and stops at "Please insert KEY diskette" (by frame 1380).
- **Settings:** `cycles = fixed 1870`; the core's defaults otherwise (svga_s3, 486, normal core, 32 MB, Sound Blaster
  Pro 2, PC speaker); start: `C:`, `cd \AIRBORNE`, `ar.exe` (in the project: Initial Drive C, Chimera's mouse driver
  off and a one-section .conf).
  The game is played in MCGA mode with the keyboard.
- **Frames:** 168931, power-on to the Ranger Assignment screen after the last assessment, at DOSBox-X's 70.086 Hz
  (mode 13h): 40:10.33.
- **Movie file:** `airborne-ranger-career-1870.chimeraProject`: the 168931 frames' keys, the two disk images and the
  .conf by SHA1, the settings above.
- **No earlier movie** of the game was found on TASVideos.
- **Goals:** completes all 12 missions in the menu's order; career mode (one Veteran ranger, PFC "eien86", through
  every mission, promoted after each of missions 1-10); hardest difficulty (Hard); manipulates luck.

### What makes it slower than it could be (chosen for watching)

- **CPU speed.** The game's speed follows the emulated CPU's. 1870 cycles is 10 % above 1700, which is 21 % above the
  8 MHz machine of 1400 cycles; more cycles would be faster.
- **Holds.** Every assessment, promotion and next briefing screen stays up for at least 141 frames (2 s) before the
  Enter that leaves it.
- **Game speed and sound.** The combat runs at the default speed (4) with the sound on: the speed keys and the sound
  key are never pressed.
- **No soldier fights.** The ranger avoids soldiers and kills only where the route needs it. The exception is mission
  11 (Create a Diversion): after the buzzer he fights to keep the diversion going, as the mission asks.
- **The Osprey.** The recall (`1`) is pressed so the plane lands as he arrives at the pickup.

## What we did

- **A reconstruction of the game.** AR.EXE 441.01 was recompiled to C++20 and runs on a mirror of the emulator's
  machine (DOSBox-X's cycles, event queue, PIC, PIT, keyboard and VGA timing, BIOS and DOS). It was checked against the
  emulator record for record (every event, interrupt and frame of a run) and byte for byte (the memory).
- **Searches.** A steppable core made from it drives JaffarPlus: one search, or a few, per mission's combat (the walk,
  the weapons, the targets, the pickup), with sweeps for the menus, the supply pods and the drop.
- **Luck.** The random number generator has one cycle of 496 seeds, and the menus' waiting loops call it many times a
  frame. So the Enter on the supply-pod screen picks the mission's map, and the deploy and map-screen Enters pick the
  combat's seed.
- **The copy checks** are passed as the game asks: the Fatigue Test is answered, and the key disk is read.
- **The career.** Missions 2-12 were first played by a Practice Ranger. They were then replayed after the career
  menus (Veteran, eien86), keeping every mission's combat: the Enters moved until each mission got its seeds back. In
  missions 11 and 12 the mission clock also had to tick on the same game frames: mission 11 waits 380 frames more than
  the seeds alone needed, mission 12 one frame.
- **Checks.** The whole movie, played by the emulator, leaves its memory equal to the reconstruction's at 116 points
  (0 of 655,360 bytes each): in every mission after the briefing and the supply pods, in the combat, at its end and at
  each end screen. The run captured for the video matched again at all 116, and its pictures match the
  reconstruction's at 36 points (pixel for pixel, allowing the emulator's picture, scanned while the frame runs, to
  trail by a frame or two).

## The missions

| # | Mission | Terrain | Frames | Length | Time | Running | Combat (map Enter to climb end) | After it |
|---|---|---|---|---|---|---|---|---|
| 1 | Destroy a Munitions Depot | Desert | 0-13402 | 13403 | 3:11.24 | 3:11.24 | 2767-12645 (9878, 2:20.94) | Corporal |
| 2 | Steal a Code Book | Temperate | 13403-24821 | 11419 | 2:42.93 | 5:54.16 | 14990-24058 (9068, 2:09.38) | Sergeant, Commendation 1 |
| 3 | Disable Enemy Aircraft | Arctic | 24822-36570 | 11749 | 2:47.64 | 8:41.80 | 26409-35801 (9392, 2:14.01) | Staff Sergeant, Commendation 2 |
| 4 | Capture an Enemy Officer | Desert | 36571-47043 | 10473 | 2:29.43 | 11:11.23 | 38053-46266 (8213, 1:57.18) | Platoon Sergeant |
| 5 | Cut a Pipeline | Temperate | 47044-59545 | 12502 | 2:58.38 | 14:09.61 | 48566-58762 (10196, 2:25.48) | Sergeant Major, Bronze Star |
| 6 | Knock Out Enemy Radar Array | Arctic | 59546-72295 | 12750 | 3:01.92 | 17:11.53 | 61170-71506 (10336, 2:27.48) | Second Lieutenant, Silver Star |
| 7 | Disable SAM Site | Desert | 72296-84930 | 12635 | 3:00.28 | 20:11.81 | 73930-84134 (10204, 2:25.59) | First Lieutenant, Distinguished Service Cross |
| 8 | Liberate a P.O.W. Camp | Temperate | 84931-95609 | 10679 | 2:32.37 | 22:44.18 | 86466-94805 (8339, 1:58.98) | Captain |
| 9 | Photograph an Experimental Aircraft | Arctic | 95610-107215 | 11606 | 2:45.60 | 25:29.77 | 97185-106404 (9219, 2:11.54) | Major |
| 10 | Free the Hostages | Desert | 107216-117452 | 10237 | 2:26.06 | 27:55.83 | 108818-116635 (7817, 1:51.53) | Lieutenant Colonel |
| 11 | Create a Diversion | Temperate | 117453-157815 | 40363 | 9:35.90 | 37:31.74 | 119402-156991 (37589, 8:56.32) | the score (160,900) |
| 12 | Delayed Sabotage | Arctic | 157816-168930 | 11115 | 2:38.59 | 40:10.33 | 159361-168427 (9066, 2:09.35) | the score (175,500) |

The combat is 139317 of the 168931 frames (82 %); the rest is menus, briefings, the supply
pods, the drop and the held screens.

## Techniques

- **The drop.** The supply pods are released from the plane so they land on the ranger's walk. The jump comes on a set
  frame of the plane's pass, and the parafoil is turned at every step on the way down.
- **Weapons.** The depot's fuel dumps (mission 1) take the LAW or a time bomb: a grenade's blast does not count. The
  jets on the airfield (mission 3) take a LAW or a time bomb: no carbine shot can hurt one.
- **The recall.** `1` sets the mission clock to 040 at Hard, and the Osprey comes in when it reaches 000; the recall
  is timed so the plane is down as the ranger reaches the pickup. Mission 11 has no recall: it ends when its clock
  reaches 000.
- **The sound stall.** Where the combat's opening sound would hold the ranger still, F1 (a weapon key) at the start
  ends it.

## Possible improvements

- Faster: more cycles, no holds, the speed keys, the sound off. Each is a choice made for watching (above).
- Each mission's combat comes from its own searches, not one search over the whole movie. A route through the menus
  that gives the same seeds sooner, or other seeds with a shorter combat, may exist.

## Thanks

The DOSBox-X team, whose emulator plays the movie.
