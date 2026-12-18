# Airborne Ranger (DOS) "all missions" in 42:49.83 (180110 frames)

## The facts

- **Game:** Airborne Ranger (MicroProse, 1988), version 441.01, booted from the original 720 KB floppy
  (`disk1.img`, SHA1 `a27d14aa86005ed22cb0207214fdbb8b0afcfb5e`). The movie installs the game onto DOSBox-X's
  built-in empty 21 MB hard disk (`formattedHardDisk = "21mb"`), swaps A: to the key disk (`keydisk.img`, SHA1
  `e9ace0f6ad83767fd1158be4d1fddb9b17f621ee`, a 360 KB image created with Chimera's Media Maker using
  `"38:0:3=0606;39:0:3=0606"`), and runs `C:\AR`. No premade hard-disk image or `.conf` file is used.
- **Emulator:** Chimera's official CI DOSBox-X core (`dosbox-x.chimeraCore` from commit
  `17d5b9c21dfa557b329857c9396c1862de7db188`, SHA1 `8d89166280fcd2aee74254ee12124a5ef335d452`), which includes
  the `badSector` sync setting (`chimera-core-dosbox-x#6`), Media Maker floppy creation (`chimera#853`), and the
  floppy-swap DPB fix (`chimera-core-dosbox-x#7`). With `badSector = "0:26:0:1:10;0:27:0:1:10"`, sector 1 on
  tracks 38 and 39 answers a read with BIOS error `10h`, passing the game's `1CA4` key-disk check automatically.
- **Settings:** `cpuCycles = 1870`, `formattedHardDisk = "21mb"`, `chimeraMouseDriver = false`,
  `badSector = "0:26:0:1:10;0:27:0:1:10"`; the core's defaults otherwise (`svga_s3`, `486`, `normal` core, 32 MB,
  Sound Blaster Pro 2, PC speaker, `initialDrive = "auto"`). The game is played in MCGA mode with the keyboard.
- **Frames:** 180110, power-on to the Ranger Assignment screen after the last assessment, at DOSBox-X's 70.086 Hz
  (mode 13h): 42:49.83.
- **Movie file:** `airborne-ranger-career-1870.chimeraProject`: the 180110 frames' keys, `disk1.img` and
  `keydisk.img` (both slot `floppy`) by SHA1, and the settings above (zero premade `.hdd`, zero `.conf`).
- **No earlier movie** of the game was found on TASVideos.
- **Goals:** completes all 12 missions in the menu's order; career mode (one Veteran ranger, PFC "eien86", through
  every mission, promoted after each of missions 1-10 to Lieutenant Colonel, final score 175,500); hardest
  difficulty (Hard); manipulates luck.

### What makes it slower than it could be (chosen for watching)

- **Floppy install at power-on.** Copying `A:\*.*` to `C:\` and swapping to `keydisk.img` takes ~128 frames
  before launching `C:\AR`.
- **CPU speed.** The game's speed follows the emulated CPU's. 1870 cycles is 10 % above 1700, which is 21 % above the
  8 MHz machine of 1400 cycles; more cycles would be faster.
- **Holds.** Every assessment, promotion and briefing screen stays complete for at least 141 frames (2 s) before the
  Enter that leaves it, and the final Ranger Assignment screen stays up for 145 frames.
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
- **The copy checks** are passed as the game asks: the Fatigue Test is answered, and `keydisk.img` is read.
- **The career.** Missions 2-12 were first played by a Practice Ranger, then aligned behind the career menus and the
  floppy install on `17d5b9c`, preserving every mission's exact combat sequence by shifting the menu, supply-pod,
  deploy, and map-screen Enter timings until each mission received its exact map and combat RNG state.
- **Checks.** The packaged `.chimeraProject` was verified end-to-end (frames 0-180109) in a clean directory containing
  only `disk1.img` and `keydisk.img` on the `17d5b9c` CI core (`flags=0`, without `--allow-core-mismatch`) via both
  `chimera-run --project` and `libchimera`: mission 1 passes the `1CA4` key-disk check (`[DS+0xE2A4]=1`,
  `[DS+0xE244]=0x12`), all 12 missions finish with `[DS+0xBE4B]=2`, `[DS+0xA2D7]=0`, `[DS+0xA2D3]=1`,
  `[DS+0xA2C9]=0` and 0 bytes diff across `DS:BE00..C900` against the reconstruction, ranks progress 1-10 to
  `LTC eien86` (`175500`), and clearing `badSector` fails mission 1's key check (`[DS+0xE2A4]=0`).

## The missions

| # | Mission | Terrain | Frames | Length | Time | Running | Combat (map Enter to climb end) | After it |
|---|---|---|---|---|---|---|---|---|
| 1 | Destroy a Munitions Depot | Desert | 0-14469 | 14470 | 3:26.46 | 3:26.46 | 4591-14469 (9878, 2:20.94) | Corporal |
| 2 | Steal a Code Book | Temperate | 14470-26146 | 11677 | 2:46.61 | 6:13.07 | 17078-26146 (9068, 2:09.38) | Sergeant, Commendation 1 |
| 3 | Disable Enemy Aircraft | Arctic | 26147-38034 | 11888 | 2:49.62 | 9:02.69 | 28642-38034 (9392, 2:14.01) | Staff Sergeant, Commendation 2 |
| 4 | Capture an Enemy Officer | Desert | 38035-49159 | 11125 | 2:38.73 | 11:41.42 | 40946-49159 (8213, 1:57.18) | Platoon Sergeant |
| 5 | Cut a Pipeline | Temperate | 49160-62486 | 13327 | 3:10.15 | 14:51.57 | 52290-62486 (10196, 2:25.48) | Sergeant Major, Bronze Star |
| 6 | Knock Out Enemy Radar Array | Arctic | 62487-75585 | 13099 | 3:06.90 | 17:58.47 | 65249-75585 (10336, 2:27.48) | Second Lieutenant, Silver Star |
| 7 | Disable SAM Site | Desert | 75586-93816 | 18231 | 4:20.12 | 22:18.59 | 83612-93816 (10204, 2:25.59) | First Lieutenant, Distinguished Service Cross |
| 8 | Liberate a P.O.W. Camp | Temperate | 93817-104688 | 10872 | 2:35.12 | 24:53.72 | 96349-104688 (8339, 1:58.98) | Captain |
| 9 | Photograph an Experimental Aircraft | Arctic | 104689-116765 | 12077 | 2:52.32 | 27:46.03 | 107546-116765 (9219, 2:11.54) | Major |
| 10 | Free the Hostages | Desert | 116766-127360 | 10595 | 2:31.17 | 30:17.20 | 119543-127360 (7817, 1:51.53) | Lieutenant Colonel |
| 11 | Create a Diversion | Temperate | 127361-167830 | 40470 | 9:37.43 | 39:54.63 | 130241-167830 (37589, 8:56.32) | the score (160,900) |
| 12 | Delayed Sabotage | Arctic | 167831-180109 | 12279 | 2:55.20 | 42:49.83 | 170476-179542 (9066, 2:09.35) | the score (175,500) |

The combat is 139317 of the 180110 frames (77 %); the rest is DOS boot/install, menus, briefings, the supply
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
