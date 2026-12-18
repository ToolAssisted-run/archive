:::toc
:::

# Human Written Notes
This is an unlicensed platformer sort of like the Adventure Island series.  

I had tried to make this tas a while back but had a lot of difficulty finding all the warps.  The game has these hidden warp points which can become active when moving past them a certain distance and/or then hitting them a number of times with the club.  I had an llm go through the game and write a script for me to identify all the warp points.  The warp points when active will move the player to the end of the map. It will take control of the character, move it to a certain spot or up a certain distance and then force the character to the end.  There are some spots that are better than others to touch the warp area.  For instance in one area if you touch it too far up, then it will move the character past the top of the screen and loop all the way back around to near the warp point again which loses a large amount of time.

There are spells here of which the most important are the Light Spell, Float Spell, and the Invincibility.  Light Spell kills anything even bosses in one hit. Float Spell acts as an infinite jump.  Invincibility makes the character invincible until the end of the level.  You can buy these from shops, but they are only single use then you have to buy them again. Most spells are not used since they take time to select and use.

Bosses have little health in the beginning but get more as the game continues so later on it is important to make use of the Spells then to save time.

The game has some odd bugs where some enemies will die, but there graphics and movements will still show. The dinosaur boss in the water with the fly buzzing around is one stage where this occurs a lot it seems. The fly and these lizards can "die" but no death animation occurs and they won't interact with the character after they get it hit which kills them.

There are various secret areas on the bottom and top of the map. Some of them make the round faster by taking those routes, but most of the time they are slower.

Now below are some notes written by the llm. There is a plain language section and a more technical section.

-----------------

# Big Nose the Caveman (USA) (Unl): game notes

<!-- Written for toolassisted.run. Part 1 is plain language. Part 2 has the technical details, each explained. -->

These notes come from reading the game's program code and from test runs in an emulator. When something was tried in a test run it says **tested**. When it was only read from the code it says **from code**: it should be right, but nobody has watched it happen yet.

The game has 26 levels spread over four islands: Paradise, Monster, Terror and Chaos. These notes count levels from 0, so "level 0" is the first level of the game (Island 1, Mile 1) and "level 25" is the last.

# Part 1: Plain-language guide

## Hidden warps

Some levels hide a secret spot that skips you straight to the end of the level.

- **Touch warps** are invisible. Walk or jump into the right spot and you warp. They are in levels 0, 1, 3, 6, 8, 9, 10 and 11.
- **Club warps** look like ordinary eggs or boulders. Hit one with your club enough times and you warp. Level 2 and level 7 each have one that needs 5 hits, level 11 has one that needs 9, and level 15 has one that needs 10.

Some warps are in side rooms rather than the main part of the level.

## Hidden shops

As well as the village shops between levels, seven levels hide a pit or door that leads into a secret shop. They are in levels 3, 6, 8, 9, 13, 20 and 24. The one in level 13 (Island 3, Mile 1, the ice level) is the "pit that hangs the game" from the Sega Master System guide. On the NES it doesn't hang: it opens Sid's shop. **Tested.**

## Shops and prices

You pay in bones. Prices go up by 3 bones on each new island, but never past 19 bones. The price display can't show numbers of 20 or more, so the most expensive items stop getting dearer late in the game.

There are eight shopkeepers, and each sells five things:

| Shopkeeper | What they sell (starting price in bones) |
| --- | --- |
| Larry | Double Club 5, Fast Club 5, Auto Club 5, Fast Stoning 5, Power Stones 5 |
| Leroy | Double Stone 5, Treble Stone 8, Stun Spell 6, Light Spell 8, Hard Feet 4 |
| Brutus | Slow Spell 8, Float Spell 12, Jump Spell 4, Quick Stop 5, Quake Spell 8 |
| Stanley | Extra Life 15, Jump Spell 4, Double Club 3, Double Stone 3, Fast Stoning 3 |
| Howard | Invincible 12, Quake Spell 5, Fast Club 5, Stun Spell 6, Power Stones 5 |
| Sid | Jump Spell 4, Hard Feet 6, Light Spell 10, Quake Spell 10, Slow Spell 5 |
| Barney | Extra Life 15, Invincible 12, Auto Club 5, Quick Stop 5, Float Spell 10 |
| Percy | Double Club 5, Fast Club 5, Treble Stone 9, Hard Feet 6, Quick Stop 5 |

Villages with three huts show up after these levels (left, middle, right hut):

| After level | Huts |
| --- | --- |
| 1 | Larry, Sid, Stanley |
| 4 | Brutus, Leroy, Barney |
| 6 | Barney, Percy, Larry |
| 9 | Howard, Brutus, Stanley |
| 12 | Sid, Leroy, Brutus |
| 14 | Howard, Percy, Stanley |
| 16 | Barney, Larry, Sid |
| 19 | Leroy, Howard, Percy |
| 21 | Brutus, Howard, Sid |

## What the items really do

The in-game names don't say much, so here is what each item does.

### Upgrades (kept until you get hit or die, see the bugs below)

| Item | What it does |
| --- | --- |
| Fast Club | Your club swing takes half as long. **Tested** |
| Double Club | Each swing hits twice, so eggs and boulders break in half the swings |
| Auto Club | Hold B to keep swinging instead of pressing it each time. **Tested** |
| Double Stone | Throw 2 stones at once |
| Treble Stone | Throw 3 stones at once |
| Power Stones | Stones fly through enemies instead of bouncing off the first one |
| Fast Stoning | Stones fly twice as fast. They don't go any further |
| Hard Feet | Landing on an enemy kills it. Doesn't work on bosses or enemy shots |

Picking up more stones in a level after the first ones also gives you Double Stone, then Treble Stone, for free.

### Spells

Press **Select** during a level to open the spell list, choose a spell and press Select or Start to cast it. You can carry three spells.

| Spell | What it does |
| --- | --- |
| Jump | Jumps about 20% higher. Small enough that it is easy to miss. **Tested** |
| Quick Stop | You slide less when you stop running. **Tested** |
| Invincible | Touching an enemy kills the enemy, and spikes and lava don't hurt you. It lasts for the rest of the level. Falling into a pit still kills you. **Tested** |
| Float | Lets you jump again in mid-air. You can keep jumping to fly up to the top of the screen. **Tested** |
| Slow | Everything else, bosses included, moves at half speed until you die or finish the level |
| Light | A flash that kills every enemy on screen, **including the boss**. Used up when cast |
| Quake | Your next landing starts a 20-second earthquake that kills every normal enemy on screen |
| Stun | Freezes normal enemies for 20 seconds. Does nothing to bosses or near the boss |

**How to use Float:** let go of A, then tap it again once you've passed the top of your jump and are coming down. Pressing A on the way up, or holding it down, does nothing. Float doesn't slow your fall.

**Spells that cancel each other:** Jump, Quick Stop, Invincible and Float share one "active" spot, and so do Slow, Light, Quake and Stun. Casting a spell from the same family throws away the one you had on. The game gives no warning.

## Bugs and tricks

1. **Getting hit while you have stones takes away every upgrade.** The game means to take only your stones, but it also wipes Fast Club, Auto Club, Hard Feet and the rest. Dying wipes them too. So bought upgrades usually last only until your first hit. Spells you are carrying are kept. **Tested.**
2. **Free Stun refills.** Open the spell list and close it again: the Stun timer goes back to a full 20 seconds without using another spell. Quake works the same way. **Tested** for Stun.
3. **Light kills any boss in one cast.** It costs 8 to 19 bones. **From code.**
4. **Invincible, Float and Slow never run out.** Only Stun, Quake and Light have a time limit. **Tested** for Invincible and Float.
5. **Buying an Extra Life when you already have 9 takes your bones and gives you nothing.** **From code.**
6. **Boss damage is kept when you die.** If you die during a boss fight, the boss is still hurt when you come back. **Tested.**
7. **A boss killed on the same frame you die comes back with 1 hit left.** **From code.**
8. **You can only have one throw of stones in the air at a time.** The game has room for more but a coding mistake stops it using that room. **From code.**
9. **Invincible lets you sink through spike and lava floors** into the pit below, which still kills you. In the levels checked, these floors are at the bottom of pits anyway. **From code.**
10. **The "boss timer glitch" from the Master System guide doesn't happen on the NES.** The clock stops when the boss dies, and the boss can't come back with 255 health. **Tested** on three bosses.

## Hidden cheat switches

The game has three leftover developer switches that are turned off. A Game Genie code or a ROM patch can turn them on: one gives **infinite lives**, one makes **shopping free**, and the third does something not yet understood. Details are in Part 2.

## Lua viewer script

A Lua script for the Chimera emulator draws all of this on screen while you play: the hidden warps (and how many club hits each one still needs), the exits to side rooms, the attack and hit boxes, how many hits the boss has left, and a map of the whole level. It works on both the Mesen and ares cores.

# Part 2: Technical reference

## How to read this part

- **Address:** every value the game keeps track of (lives, bones, which spell is on) lives in a numbered spot in the console's memory, called an address. Addresses are written in hexadecimal (base 16) with a `$` in front, like `$030F`. Hexadecimal uses 0–9 and then A–F for 10–15, so `$0A` is 10 and `$1B` is 27.
- **RAM Watch and Poke:** in Chimera, RAM Watch shows the value at an address while you play. **Poke** writes a new value there, which is how you give yourself items. **Freeze** keeps writing the value every frame so the game can't change it back.
- **Memory domain:** the part of memory RAM Watch looks in. The game's work memory is called `RAM` on the Mesen core and `CPU RAM` on the ares core. The addresses are the same on both.
- **Bit:** some addresses hold several on/off switches packed into one number. To turn on more than one, add their values together, for example `$01 + $04 = $05`.
- **ROM locations** like "b9:8AC9" point to where something is in the game's program: bank 9, address $8AC9. They are there for people who want to check the code in a debugger. You don't need them to use anything else here.

## Memory domains by core

| Core | Game memory (RAM) | Game program (ROM) |
| --- | --- | --- |
| Mesen | `RAM` (`System Bus` also works) | `PRG ROM` |
| ares | `CPU RAM` | Not available in the emulator; scripts read the `.nes` file instead |

## Handy pokes

Poke these after the level has started. The game clears spells when a level starts and when you die, so poke again after that or use Freeze.

| Address | Value | What you get |
| --- | --- | --- |
| `$030F` | `08` | Float switched on right away. **Tested** |
| `$030F` | `04` | Invincible switched on right away. **Tested** |
| `$0311` | `1B` | Float Spell put in your first spell slot, so it shows in the spell list. If that slot is in use, use `$0312` or `$0313` (`00` means empty) |
| `$030E` | `FF` | Every upgrade at once |
| `$0315` | `01` | The stone weapon |
| `$30` | `09` | 9 lives |
| `$22` / `$23` | `09` / `09` | 99 bones (each address is one digit) |

Spell ids for the spell slots: Jump `04`, Invincible `05`, Quick Stop `0E`, Quake `14`, Light `17`, Slow `19`, Float `1B`, Stun `1D`.

## Memory map

### Level and screen

| Address | What it holds |
| --- | --- |
| `$0318` | The level number times two. Divide by 2 to get the level (0–25) |
| `$05B1` | The island, 0–3 |
| `$05C2` | 1 while you are playing a level, other values on title, map and loading screens |
| `$0021` | 0 in the main part of a level, anything else in a side room |
| `$05B8` | How far the screen has scrolled, in 32-pixel steps. `$1C` and `$1A` hold the finer scroll |
| `$31`–`$33` | The level timer, one digit each (hundreds, tens, ones) |
| `$00A8` | Buttons held: A `$80`, B `$40`, Select `$20`, Start `$10`, Up `08`, Down `04`, Left `02`, Right `01` |

### Big Nose

| Address | What it holds |
| --- | --- |
| `$02` / `$03` | His position on screen, left-right / up-down. Up-down counts downward from the top of the screen |
| `$0B` | Jump phase: 1 going up, 2 coming down |
| `$12` | The short safe time after being hit |
| `$22` / `$23` | Bones, tens digit / ones digit (max 99) |
| `$30` | Lives (max 9) |

### Items and spells

| Address | What it holds |
| --- | --- |
| `$030E` | Upgrades, as on/off switches: Fast Club `$01`, Double Club `$02`, Auto Club `$04`, Double Stone `$08`, Treble Stone `$10`, Power Stones `$20`, Fast Stoning `$40`, Hard Feet `$80` |
| `$030F` | The active Jump-family spell: Jump `1`, Quick Stop `2`, Invincible `4`, Float `8`. Only one at a time |
| `$0310` | The active Slow-family spell: Slow `1`, Light `4`, Quake `8`, Stun `$10`. Only one at a time |
| `$0311`–`$0313` | Your three spell slots, holding the spell ids above. `00` = empty |
| `$0314` | The last spell you cast |
| `$0315` | Whether you have the stone weapon |
| `$0566`–`$0567` | Stun time left in frames (starts at 1200, which is 20 seconds) |
| `$0603`–`$0604` | Quake time left in frames (starts at 1200). `$0605` is 1 when a quake is waiting for your next landing |

### Enemies and boss

| Address | What it holds |
| --- | --- |
| `$062F`, then every 16 bytes | The 12 things currently loaded (enemies, platforms, eggs, warps). First byte is what kind of thing it is, then position and size |
| `$060A`, then every 5 bytes | The 6 thrown stones |
| `$00D1` | Hits the boss can still take. The boss dies at 0 |

Kinds of things (the first byte of each loaded thing): `01`–`03` enemy, `04`–`05` moving platform, `06` exit to a side room, `32`–`70` breakable egg or boulder, `40` enemy shot or hazard, `81`–`83` pickup, `84` touch warp, `C0` boss. Eggs `50`–`59` are club warps, and the number of hits they need is the kind minus `$50`, plus 1.

## How the spells work in the code

- **Float** (b15:E462): while you are coming down, a fresh press of A starts a brand-new jump, as long as you are between height `$30` and `$D7` on screen. That is why it lets you climb forever.
- **The spell list** (b9:8C09): the code that switches a spell on runs on every frame the spell list is open, not only when you pick one. It re-uses the last spell cast, which is why opening the list refreshes Stun and Quake.
- **Losing upgrades** (b12:A4DF): when you are hit while holding stones, the game writes 0 to the whole upgrade address `$030E` instead of only removing the stones. Dying does the same (b15:FE05).
- **Light vs Quake** (b15:F352 / F357): both use the same "kill everything on screen" code. Quake tells it to skip the boss, Light tells it not to.
- **Prices** (b9:8B02): base price + 3 × island number, then capped at 19.

## How levels are stored

Everything about a level is in the game's program, so a script can draw a map of each one.

- Each level has a 24-byte description (bank 1, starting at $9107). It says where the level's map and list of enemies and objects are kept.
- The map is a row of columns, each 32 pixels wide and made of 7 blocks stacked top to bottom. Each block is 4 × 4 tiles, and each tile is marked as solid, a thin platform you can jump up through, or empty.
- The objects list gives the column, kind, position and extra data of everything in the level. An exit to a side room (kind `06`) points to the side room's own map and object list.
- A hidden shop is an exit whose data has `$64` in its sixth byte. The fifth byte picks the shopkeeper.

Hidden shop locations:

| Level | Shopkeeper | Map column |
| --- | --- | --- |
| 3 | Leroy | 100 or 107 |
| 6 | Howard | 50 |
| 8 | Brutus | 80 or 81 |
| 9 | Stanley | 22 or 23 |
| 13 | Sid | 131 or 132 |
| 20 | Barney | 88 |
| 24 | Percy | 43 or 44 |

A column is 32 pixels wide, counted from the start of the level.

## Hit boxes

A hit happens when the box of one of your attacks overlaps the box of something it can hurt.

- **Big Nose's body** is a box 15 pixels wide and 32 tall, starting 8 pixels below his position.
- **The club** box changes as you swing: 21 pixels wide and 16 tall for most of the swing, a thin 21 × 8 box at the top, and a large 29 × 28 box at the end.
- **Stones** are 8 × 12 boxes. They only hurt enemies and bosses, not hazards.
- The picture on screen is one frame behind the game's memory, so a script has to draw last frame's boxes to line them up.

## Debug switches

These three bytes are 0 in the normal game. A Game Genie code or a ROM patch that sets them to any other value turns the feature on. "File offset" is the position in the `.nes` file, for patching.

| Address | File offset | Effect |
| --- | --- | --- |
| `$C037` | `$3C047` | Infinite lives |
| `$C038` | `$3C048` | Free shopping |
| `$C036` | `$3C046` | Changes which screen comes next after one of the game's screens. What it's for is not known |
