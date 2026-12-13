<!-- Swords and Serpents (NES) TAS submission notes, written for toolassisted.run formatting -->

:::toc
:::

## Summary

This run beats Swords and Serpents (NES) in [6203]{.frames fps=60.0988} frames, about 1 minute 43.21 seconds. It types a crafted password party that teleports to a hidden copy of the last floor, where one thief critical hit kills the Serpent, the game's last boss. The movie then clears the reward and ending messages to reach the congratulations screen.

| Item | Value |
| --- | --- |
| Game | Swords and Serpents (U) \[!\].nes, SHA-1 CD7C6FE5A198412CB1B9762778C28DDB63C1EF3B |
| Category | Any%, uses passwords (game and character codes) |
| Time | [6203]{.frames fps=60.0988} frames, about 1 minute 43.21 seconds at 60.0988 fps (NTSC), ending on the congratulations screen |
| Emulator | Chimera with the Mesen core (61907dd5), NES-001, power-on RAM all zeros |
| Rerecords | 18,677 |
| Movie | Swords and Serpents U password category congrats screen final input 6203.chimeraProject, branch "actual time 6203" |
| Party | Four thieves named IAGO, MASK, AJAX and ERIN |

These are the codes typed, in the order the movie enters them, 41 letters in all.

| Code | Letters | Contents |
| --- | --- | --- |
| IAGO `QMMNXPZBTW` | 10 | Thief with SHIELD, HALBERD and HELMET (equipped). The thief class and these items are the teleport |
| MASK `Z443IB` | 6 | Thief, no items |
| AJAX `U334IB` | 6 | Thief, no items |
| ERIN `AFFEARG?` | 8 | Thief, SILVER SWORD equipped |
| Game code `RF9??2JPWAS` | 11 | Start point 3. Its first three letters aim square (1,7) at IAGO's record |

## What Happens, in Plain Language

The whole game is skipped by typing in save passwords that the game was never meant to accept. Swords and Serpents lets you continue a game by typing a password for the game and one for each of your four heroes. Those passwords store the heroes' stats and the items they carry. Typing them takes most of the run, about 42 of its 103 seconds.

The goal of the game is to reach the bottom of a 16-floor dungeon and defeat the Serpent, the last boss. Beating the Serpent ends the game.

Each floor of the dungeon is a grid of 16 by 16 squares. A square is written (x, y). The x number is how far east it is, from 0 at the west edge to 15 at the east edge. The y number is how far north it is, from 0 at the south edge to 15 at the north edge. So (8,7) is square 8 across and 7 up.

**Step 1, the passwords.** I type four hero passwords and a game password. The heroes are all thieves. The first thief, IAGO, carries three ordinary items, a shield, a halberd and a helmet. The game stores a hero's class and items as numbers, and IAGO's class and those three items happen to spell "go to floor 144, square (8,7)" when the game reads them the wrong way. Only one other hero carries anything. ERIN has a silver sword.

**Does the first hero have to be a thief?** The hero that carries the teleport does. The game reads that hero's class as the kind of event, and the thief class has the same number as a teleport. A fighter or a caster in that spot would make the square do something else. The hero that lands the final blow also has to be a thief, because only thieves get critical hits. The other heroes could be fighters without costing any letters. A caster would make the game password three letters longer. I used four thieves so that every hero has a chance at a critical hit.

**Step 2, the wrong read.** The game password puts the party at a starting point that does not really exist. On that broken floor, the game looks for its list of special squares in the wrong place. The letters I typed land in that list, and they tell square (1,7) to treat the first thief's record as a teleporter.

**Step 3, the teleport.** The party starts at (2,7). I turn left to face west and take one step onto (1,7), and the game teleports the party to "floor 144". The game only has 16 floors. Floor 144 is a mirror of floor 16, the final floor, because the game's floor numbers wrap around after 128.

**Step 4, the loophole.** On the real floor 16, the developers turned off thief critical hits, so the Serpent cannot be killed in one blow. That check only looks for the exact number of floor 16. Floor 144 has the same map and the same Serpent, but a different number, so critical hits work again.

**Step 5, the kill.** The party arrives at (8,7). I turn right to face north and step into (8,8), the Serpent's room. ERIN, the thief with the sword, has the highest initiative, so ERIN acts first. The first attack (Up+A) misses. Acting lowers ERIN's initiative, but it stays the highest, so ERIN gets the next turn too, and the second attack (A) hits and is a critical. A thief's critical hit always does 255 damage, and the Serpent has 250 health, so that blow ends the game. Whether an attack hits, and whether it is a critical, depends on the frame the button is pressed, so I used my scripts to choose those frames.

**Step 6, the ending.** I close the reward and ending messages as each one allows, which brings up the congratulations screen.

## Game Mechanics

Swords and Serpents is a first-person dungeon crawler. Four heroes walk through a 16-floor dungeon, fight monsters, and win by beating the Serpent, the last boss, at the bottom. These are the rules the run depends on.

**The party.** Each hero has a class. Casters can learn spells, fighters fight, and thieves fight with a special power, the critical hit. Each hero has three stats from 0 to 20, one of them agility, plus life (health) up to 31 from a password, and six item slots. An item can be carried or equipped (worn or held ready). Each item says which classes may equip it.

**The dungeon.** Each floor is a 16 by 16 grid of squares, with walls between some of them. Some squares hold an event, such as a teleporter, stairs, a trap, a message or a fixed fight. Walking also triggers random fights, with a 1 in 10 or 1 in 20 chance on each step. The final fight is the Serpent on floor 16, square (8,8). Winning it ends the game.

**Battles.** Heroes and monsters take turns in an order set by initiative, a number rolled each round. The highest initiative acts next. Acting lowers that number by 5, and a new round is rolled once everyone is at 0. On a hero's turn the game checks the controller once. A, Up+A and Down+A are three attack styles, and no button passes the turn.

**The three attack styles.**

- **A** is the plain attack. It changes nothing about the hit or the damage.
- **Up+A** is a power attack. The defender adds 4 to its roll, so it misses more often, but a hit does a quarter more damage.
- **Down+A** has no general effect. It only matters against monsters that are strong or weak against it.

Every monster has two hidden lists of styles. Against a style on its strong list it adds 4 to its defense, and against a style on its weak list it takes 4 off. The Serpent is strong against Up+A and Down+A and weak against nothing. So against the Serpent, plain A is the easiest to land, Down+A adds 4 to its defense, and Up+A adds 8 (4 for the power attack and 4 for the strong list).

**Number of hits.** One attack can strike 1 to 4 times, and the weapon decides the most it allows. Each hit goes to the next living monster and rolls separately to land and to do damage.

**Hitting.** A hit only hurts if it lands. The attacker rolls a number from 0 to 9 and adds their agility and their weapon's to-hit bonus. The defender rolls 0 to 9 and adds their defense. The hit lands if the attacker's total is at least the defender's. A monster with very high defense can never be hit.

**Damage and critical hits.** A hit does weapon dice plus a strength bonus. If the attacker is a thief, the game makes one more roll after the hit lands. If that roll is below the thief's agility (out of 256), the hit becomes a critical and does 255 damage, enough to kill almost anything. The developers switched critical hits off on floor 16, so the Serpent normally has to be worn down.

**Defense.** A hero's defense is their agility plus the armor value of every item they have equipped. When a monster attacks, it rolls 2 to 12, all equally likely, and adds its to-hit. If the total is higher than the hero's defense, the attack hits. Armor only makes a hit less likely. It never lowers the damage, which comes from the monster's own dice.

A roll of 11 or 12 does not count as 11 or 12. The game turns it into 128 plus the monster's to-hit, so every monster attack has at least a 2 in 11 chance (about 18%) to hit, no matter how much armor a hero wears.

**Stacking armor with passwords.** The equip menu lets a hero wear one item of each kind, but a password can equip anything. The best armor in the game is MAGIC PLATE, worth 7. Six equipped MAGIC PLATEs and agility 20, the highest a password allows, make a defense of 62. That blocks every ordinary roll from weaker monsters, but it is far short of 128, so the rolls of 11 and 12 still hit. We tested a smaller version in the emulator. A password with two FIRE SWORDs and two HELMETs, all equipped, gave ERIN armor class 8, because the game adds the armor value of each copy (2 each).

**Stacking weapons does not work.** A password can equip two weapons too, but only one of them is used. When a hero attacks, the battle code goes through the item slots in order and stops at the first equipped weapon. That one weapon sets the to-hit, the damage and the number of hits. Every other equipped weapon is skipped, apart from its armor value.

**The SHIELD spell.** Casting SHIELD sets a counter to 100. While the counter is above 0, every hero gets +1 armor class whenever their status panel is redrawn, and the spell redraws them right away. The counter drops by 1 on every step, every turn and every battle round. So SHIELD is only worth +1. We checked the countdown in the emulator, where the counter went from 100 to 99 after one round of the Serpent fight.

**A +3 bonus that is thrown away.** The game was meant to give a hero +3 defense when the player controlling that hero holds A as a monster attacks, a kind of brace. The game supports several controllers and reads the buttons of up to four pads into `$29` to `$2C`. The defense code at `$ECDF` reads the A button for the hero being attacked and works out defense + 3, but the next instruction loads the defense from before the bonus and uses that. So the +3 never counts. In one-player mode only pad 1 is read, so it could only ever have helped the first hero.

**Technical details.** Defense `$71` = record +`$08` (agility) + record +`$14` (armor class). The monster roll at `$ECC4` is 2 to 12, and 11 or 12 becomes `$80`, before adding the monster's to-hit (record +1). The hit test at `$EA11` hits when `$71` is lower than `$73`. Armor class is rebuilt by the status panel routine at `$DB36` as the sum of item byte +`$12` over all equipped items, plus 1 while the SHIELD counter `$99` is not 0. SHIELD sets `$99` to 100 (bank 6 `$B609`), and `$C88E` counts it down. The battle weapon search is at `$F47B`.

**After a fight.** The party gets gold and experience, and there is a 1 in 5 chance of an item, picked from a list for that floor. Each reward is a message the player has to close.

**Luck.** The game's dice are not truly random. Every roll mixes in a counter that ticks 60 times a second, so pressing a button one frame later can turn a miss into a hit. A tool-assisted run uses this to choose the frame for every important press.

**Passwords.** To continue a game, the player types one password per hero and one for the game. A hero's password holds their class, stats, life and items. The game password holds the party's progress and which of three start points to load.

## Technical Description

The run chains four bugs. A start point that does not exist, a list of special squares read from the wrong memory, floor numbers that wrap around, and a critical-hit check that only blocks one exact floor number. Each part below starts with what it means, then gives the details.

### Reading the Numbers

- A number with `$` in front is hexadecimal (base 16). `$0F` is 15, `$8F` is 143 and `$FF` is 255.
- A byte is one memory slot and holds a number from 0 to 255.
- RAM is the console's working memory, and a RAM address such as `$0615` names one byte of it. ROM is the cartridge's fixed program and data, which nothing can change.
- The floor index is the level shown on screen minus 1. LEVEL 16 is index 15 (`$0F`) and LEVEL 144 is index 143 (`$8F`).
- Squares are (x, y). The x number counts east from 0 to 15 and y counts north from 0 to 15.

### Where the 6,203 Frames Go {#frame-budget}

| Frames | Count | Seconds | What happens |
| --- | --- | --- | --- |
| 0 to 3808 | 2,509 | 41.7 | Typing 41 letters and 5 DONEs on the code grid |
| 0 to 3808 | 1,300 | 21.6 | Title, menus and screen changes between the codes |
| 3809 to 4210 | 402 | 6.7 | Turn left (3889), step onto (1,7) (3902), close the teleport message (4176), turn right (4197), step north into the Serpent (4210) |
| 4211 to 4386 | 176 | 2.9 | The fight. ERIN attacks twice. Up+A at [4371]{.frames fps=60.0988} misses (to-hit 35 against 37). A at [4386]{.frames fps=60.0988} lands (35 against 35) and is a critical for 255. The Serpent's health is 0 on frame 4387 |
| 4387 to 6202 | 1,816 | 30.2 | Reward and ending messages, each closed with A when it allows (4543, 4589, 6031, 6088, 6145, 6202), ending on the congratulations screen |

On the code grid each cursor move costs 14 frames and each letter about 16, so every letter is time. A silver sword costs 2 letters per thief, so only ERIN carries one. The others hold nothing except IAGO's three teleport items.

### 1. Passwords

**What it means.** We worked out the password format exactly, so we can write any hero the format allows.

Each field (class, items, life, stats) is scrambled with a key made from the hero's name, packed into a 128-bit buffer, and closed with a 3-bit checksum. The buffer is then read out 5 bits at a time, and each 5-bit value is one of 32 letters (`?234679ABCEFGHIJKLMNOPQRSTUVWXYZ`). A Python tool, sscodes.py, does this both ways and matches codes the game itself printed.

- A hero's password is 28 bits plus 7 bits per item, so 6 letters with no items, 8 with one and 10 with three. The class does not change the length.
- The game password leaves out 14 spell bits when nobody is a caster. That makes it 11 letters instead of 14, one reason the party has no caster.

### 2. The Start Point That Does Not Exist

**What it means.** A password can start the party on a floor that is not in the game, where the game reads our typed letters as part of the map's special squares.

The game password has a 2-bit start point. Values 0 to 2 are floors 1, 5 and 10. Value 3 is an unused entry, floor index `$14` (LEVEL 21), square (2,7). The game looks up that floor's list of event squares at `$A0EA + 2 × floor`, which for index 20 points into RAM at `$02AD` instead of ROM.

The letters just typed are still in RAM at `$02D1`, which is entry 12 of that list. An entry is three bytes, the square (`x × 16 + y`) and a two-byte address of the event to run. So the first three letters of the game password decide that square (1,7) runs whatever is stored at `$060B`.

### 3. A Hero as a Teleporter

**What it means.** The event the game runs is really the first hero's class and items, and they happen to read as "teleport". This is why that hero has to be a thief.

`$060B` is the first hero's class byte. An event's first byte is its type, and type 2 is a teleport, followed by floor, x and y. A thief is class 2, so only a thief reads as a teleport. The next three bytes are the hero's last three item slots, stored in reverse order, with 128 added for an equipped item.

| Address | What the hero data is | Value | What the event reads |
| --- | --- | --- | --- |
| `$060B` | Class, thief | 2 | Event type 2, teleport |
| `$060C` | HELMET, equipped | 15 + 128 = 143 (`$8F`) | Floor index 143 = LEVEL 144 |
| `$060D` | HALBERD | 8 | x = 8 |
| `$060E` | SHIELD | 7 | y = 7 |

### 4. Why Floor 144 Is a Copy of Floor 16

**What it means.** The game keeps a table entry for every floor, but it finds the entry with a sum that wraps around after 255, so floor 144 lands on floor 16's entry.

Every floor table holds two bytes per floor, so the game doubles the floor index to find its place. The doubling is done in one byte (the `ASL` instruction), which drops anything above 255. For index 143, 143 × 2 = 286, and 286 − 256 = 30 = 15 × 2, the place of index 15. That is true for the walls (`$CBFA`), the event squares (`$A0EA`), the monsters (`$E4F2`) and the item drops (bank 6 `$B578`). So LEVEL 144 has floor 16's walls, the Serpent at (8,8) and floor 16's drops.

### 5. The Critical-Hit Check

**What it means.** The code that turns off critical hits on floor 16 compares the floor number itself. This means the floor 144 is not blocked from using critical hits.

After a thief's hit lands, the damage code at `$ED85` checks three things at `$EDEE`. The class is 2 (thief), the floor index is not exactly `$0F` (15), and a random number from 0 to 255 is below the thief's agility. If all three hold, the damage is 255. At index `$8F` the floor test passes. The Serpent has 30 to-hit, 27 defense and 250 health, and the kill check (`$E918`) needs damage of at least its health, 255 against 250.

### 6. Luck Manipulation

**What it means.** The dice depend on the exact frame of each button press, and the scripts show in advance which frames give a hit and a critical.

The random-number code at `$DAE8` adds a frame counter (`$1E`, 0 to 59, ticking once per frame) to four bytes (`$A2` to `$A5`) in a chain and returns the last one. Those bytes only change when the game rolls, so a press one frame later changes what every later roll gives. The final movie uses the Mesen core with power-on memory set to all zeros, so the dice start from the same place every time.

- **Hit roll.** 0 to 9 + agility + weapon to-hit, against 0 to 9 + defense. Up+A adds 4 to the defense. The monster record's byte 7 lists the styles it is strong against (4 more) and byte 6 the styles it is weak against (4 less). The Serpent's bytes are `$45` and 0, so it is strong against Up+A and Down+A. With agility 20 and no weapon, the best total is 29 against 27 to 36 for plain A, so an unarmed thief lands only about 6% of the time. The silver sword adds 10, which makes it about 79%. ERIN's Up+A at 4371 rolled 35 against 2 + 27 + 8 = 37.
- **Number of hits.** The game rolls 1 to 4 until the result is below `$7F`, the weapon's hit value plus 1. The silver sword gives one hit.
- **Critical roll.** After a hit lands, a number from 0 to 255 below agility, 20 in 256 for agility 20.
- **One press per turn.** Each hero's turn reads the controller once (`$E85C`). No button passes the turn.

### 7. Two Ways an Attack Can Freeze the Game

**What it means.** Some attackers make the game roll the same die forever, so they had to be kept out of the fight.

The number-of-hits roll at `$E8D9` repeats until the result is below the limit in `$7F`. If the limit is 1 or less, no roll of 1 to 4 can ever be below it, and the game hangs. An unarmed hero never sets the limit and reuses the last one in memory. Item 17, the second PLUS 2 SWORD, has a hit value of 0, so its limit is 1. [The journey section](#journey) below tells how we found both.

### 8. Lua Tools

All scripts draw in black space added around the game picture, so nothing covers the game. ss\_combined.lua runs them all at once.

| Script | What it shows or does |
| --- | --- |
| ss\_crit\_predictor.lua | Plays each attack forward in a simulation and lists the frames that give a critical, for A, Up+A and Down+A |
| ss\_enemy\_list.lua | Each monster's health, initiative and status, until the fight is fully over |
| ss\_encounter\_predictor.lua | Which step frames start a random fight |
| ss\_initiative.lua | Each hero's initiative after pressing A, and the next round's rolls |
| ss\_battle\_bruteforce.lua | Tries every choice in a fight in the emulator and writes the fastest win into the movie |
| ss\_events.lua | Event squares here, ahead and behind, and the flight counter |
| ss\_map.lua | The floor's map with the party's position |
| ss\_drops.lua | What a fight can drop, and the frames that give an item |

## The Journey to This Run {#journey}

This route took a lot of research, and most of what we tried did not work. I did the work with an AI assistant (Claude) that read the game's code, wrote the tools and tested ideas in the emulator. Each stage below has a plain part and a technical part.

| Stage | Outcome |
| --- | --- |
| Building the tools | Success. Exact dice model, crit predictor, brute-forcer |
| Power-on memory and sub-frame input | Dead end for this route |
| Walls, fixed fights, the developer level select | Dead end. No wall clip, and the level select only reaches floors 1 to 16 |
| Cracking the passwords | Success. Our own codes, and a teleport made from a hero |
| The unkillable monster on floor 21 | Dead end. It can never be hit |
| The real floor 16 | Dead end. The Serpent is immune to critical hits there |
| Side bugs | Detours. Health wraparound, the initiative bug, too many monsters, Thunder, monsters that act at 0 health, spells from a seventh item, gear limits, duplicate items, borrowed hits and two freezes |
| The landing-pad warp | Explained |
| Hunting for floors 48 and 176 | Dead end, but it led to the answer |
| Floor 144 | The breakthrough |
| Putting it together | The final run |

### Building the Tools

**In plain words.** Battles in this game are pure luck, so first we needed a way to see the luck coming. We wrote scripts that show, before you press a button, whether an attack will land and whether it will be a critical. Another script plays out every choice in a battle by itself and finds the fastest win.

**Technical details.** The dice code at `$DAE8` was rebuilt from the game's program and matched all 42 attacks in my test movie, including a critical at frame 4413. The brute-forcer saves the emulator's state, tries each button choice on each frame that reads the controller, and keeps the best. It won a spider fight on its own.

### Power-On Memory and Sub-Frame Input

**In plain words.** We learned that the game never sets up its dice when the console is switched on, so the starting luck comes from whatever is in memory at power-on. We also tried pressing buttons partway through a frame. Neither helped this route.

**Technical details.** `$A2` to `$A5` are never cleared, so the dice start from the power-on memory pattern. Trying many patterns changed the first random fight but could not avoid it. Presses inside a frame change nothing, because the frame counter `$1E` only moves once per frame.

### Walls, Fixed Fights and the Developer Level Select

**In plain words.** We looked for a way through walls and did not find one. We did find a hidden developer button code. While walking around the dungeon, you hold A the whole time and press a long pattern on the control pad. Up, then Right, then Left, then Down, each one tapped with and without B, and finish with Select and then Select+Start. A "DUNGEON LEVEL" menu appears. Up and Down choose a floor from 1 to 16, and A teleports the party there. It only offers the real 16 floors, and floor 16 still has critical hits switched off, so it could not give us a one-hit kill.

**Technical details.** The full sequence, holding A throughout, is A, A+Up, A+B+Up, A+Up, A, A+Right, A+B+Right, A+Right, A, A+Left, A+B+Left, A+Left, A, A+Down, A+B+Down, A+Down, A, A+Select, A+Select+Start. One frame per step is enough. The menu is bank 6 `$B6B8`, and each floor has a fixed landing square (`$B755`). Arriving does not trigger that square's event. No wall clip exists in the movement code. Won fixed fights are bits at `$2A9`, and running from a fight pushes the party back while the fight stays.

### Cracking the Passwords

**In plain words.** We worked out exactly how the game turns heroes into passwords, so we could write our own. That let us give heroes any stats and items within the password's limits, and start the party on a floor that does not exist, LEVEL 21.

**Technical details.** sscodes.py encodes and decodes both formats and matches codes the game printed. Start point 3 puts the party on floor index `$14` (LEVEL 21), whose event list is read from RAM at `$02AD`, where the typed letters at `$02D1` become an event entry.

### Dead End. The Unkillable Monster on Floor 21

**In plain words.** Our first ending used a hero's health number as a "start the final battle" command, because the final battle is event number 22. It worked, and the fight started on floor 21. But the monster it summoned could never be hit, not even once.

Here is why. A hit lands only if the attacker's roll is at least the defender's. The attacker's roll is 0 to 9, plus agility (at most 20 from a password), plus the weapon's to-hit bonus (at most 12). The best possible total is about 44. This monster's defense is 238, so its roll is 238 to 247. No attack can ever reach it. A thief's critical is only rolled after a hit lands, so it cannot help, and the fight can never end.

**Technical details.** Code RP9LS???2ZFUJ? pointed square (1,7) at `$0615`, IAGO's maximum life. Life 22 reads as event 22, the final fight, whose win runs the ending at `$B2EC`. Event 22 always fights monster group 0 of the current floor. On floor `$14` that record is leftover data with to-hit 236, defense 238 and health 240, and it never acts. Its defense cannot be changed. The record is copied from ROM when the fight starts, and the game only ever writes a monster's health afterwards.

### Dead End. The Real Floor 16

**In plain words.** Our second idea made the first hero's class and items spell out a teleport to the real final room. That worked too, but on the real floor 16 critical hits are switched off, so the Serpent could only be worn down slowly.

**Technical details.** The teleport (`$060B` = 2, then floor, x, y) reached floor `$0F`, where the check at `$EDEE` blocks the thief's critical.

### Detour. The Health Wraparound {#detour-the-health-wraparound}

**In plain words.** A hero's health is stored in one byte. When damage is subtracted, the game only treats the result as "dead" if it looks negative. A big enough hit makes the number wrap all the way around, so a nearly dead hero suddenly has very high health, and even a dead hero can come back. It was a fun bug, but it does not reach the ending.

**Technical details.** Monster hits (`$EA2D`) and traps (bank 6 `$B2BA`) do life minus damage, and set life to 0 only if bit 7 is set (128 to 255). With damage of life + 129 or more, the result wraps to 0 to 127. We set this up with a trap event built from the code letters and 160 damage. Lives 22, 31, 0 and 31 became 118, 127, 96 and 127.

### Detour. The Initiative Bug

**In plain words.** A hero's initiative is a roll plus agility, another stat and the weapon's bonus, minus how much life the hero has lost. That sum is kept in one byte. If the lost life is bigger than everything else, the number wraps around to a huge value near 250. Each action only takes 5 off, so that hero gets about 45 turns in a row before anyone else moves. The opposite also works. A hero with more life than their maximum gets about 146.

This was our first plan for the Serpent. A password hero with almost no life would attack over and over before the Serpent could act. But each of those turns is a normal attack with its own messages, and the Serpent has 250 health, so it would take many turns. Once floor 144 made critical hits possible, a single critical did the job in one turn, which is much faster.

**Technical details.** Party initiative at `$EB8D` is 0 to 9 + agility (+8) + stat +7 + the weapon's initiative byte (+0C, or 1 with no weapon) minus (max life `$15` minus life `$09`), all in 8 bits. Passwords allow any stat from 0 to 20 and life below maximum. For example agility 20, the other stat 0, a Great Sword (+2) and life 1 of 31 gives 0 to 9 + 22 − 30, which wraps to 248 to 255 for most rolls. CoolHandMike described this idea in a forum post on speedrun.com.

### Detour. Fights with Too Many Monsters

**In plain words.** The game never checks how many monsters a fixed fight asks for. It has room for 8. With our password tricks we could ask for more, and the extra monsters spill into other parts of memory. Nine to sixteen monsters scramble the sprites but the fight still runs. More than that overwrites the game's most important variables, and the game freezes.

**Technical details.** A fight event's second byte is the monster count, and `$E512` copies that many 16-byte monster records to `$680` with no limit (room for 8). We built the event from the code letters and the first hero's items (item 7 = fight, then group, then count). Count 16 overwrites the sprite page `$700` to `$7FF`. Count 40 runs past the end of RAM into the zero page (`$0000` onward), and the game hangs. We tried to use it to set the "game won" flag `$B7` (count 36 or more), but the same copy also wipes the floor, position and the program's own pointers, so the game always hung. A sweep in the emulator tried all 102 allowed group numbers with counts 24 to 40 and found nothing usable. An offline simulation found that group 18 with count 150 sets all four heroes' agility to 255, which we confirmed in the game, but the game was dead by then.

### Detour. Thunder and Other Multi-Hit Spells Waste Hits on Dead Monsters

**In plain words.** Some spells strike more than once. Thunder strikes once or twice, and Phalanx and Stun up to three times. Each strike moves on to the next monster in line, and the game never checks whether that monster is still alive. If it is already dead, the strike is spent on nothing and the living monsters are missed. With only one monster in the fight, every strike lands on it. Our run has no caster, so this never comes up, but it explains odd spell results in normal play.

**Technical details.** The multi-target spell code at `$EF54` sets the number of hits from the spell's byte +`$14`. After each hit, the target `$85` steps to the next monster and wraps at the monster count `$83`, with no check of the monster's health. Only the first target is picked from the living monsters (`$F4E9`).

We tested it in the emulator on the Serpent fight, with memory edits that made ERIN a caster who knows Thunder and added two copies of the Serpent's record. Thunder rolled two hits each time.

- **Three monsters, the second and third dead.** The first hit struck the living monster for 8 (250 to 242). The second hit went to the dead monster behind it, and the living monster took no more damage.
- **Three monsters, only the second dead.** The first hit struck the third monster for 8, the target wrapped around to the first monster, and it took 7.
- **The Serpent alone.** Both hits struck it, 8 and 7 (250 to 235).

The edits were thrown away afterwards, and the movie is unchanged.

### Detour. Monsters That Keep Fighting at 0 Health

**In plain words.** Gyre described this on the TASVideos forum as the zombie attack bug. When a monster dies, the game sets its health to 0 and its initiative to 0, so it stops taking turns. But when a new round starts, the game hands out fresh initiative to every monster in the fight without checking whether it is alive. Dead monsters get turns again and keep attacking, and since they are already at 0 health there is no way to kill them a second time. The fight only ends when every monster is at 0 health, so the party has to kill the living ones while the dead ones keep hitting.

There is a second, smaller way in. If a hit does exactly as much damage as the monster has health left, the game subtracts the damage, which leaves 0 health, but skips the step that zeroes the initiative. That monster can act again in the same round.

**Technical details.** The round reroll at `$EB64` gives every monster from 0 to the count `$83` new initiative (0 to 9 + record byte 3 − `$77`) with no health check. The kill code (melee `$E918`, spells `$EF9A`) zeroes health and initiative only when the damage is greater than the health. When they are equal it takes the subtract path, which leaves the initiative alone.

We tested it in the emulator on the Serpent fight. Memory edits added a second, dead monster (health 0, initiative 0) and let ERIN's turn end the round. At the new round the dead monster rolled initiative 204, took its turn, and hit IAGO for 5 (31 to 26).

### Detour. Spells from a Seventh Item

**In plain words.** A hero has six item slots, but the hero password stores the number of items in 3 bits, so it can say 7. The game writes the seventh item into the next byte of the hero's record, which is the list of spells the hero knows. The first item typed in the password is the one that spills over, and an equipped item adds 128, which turns on more spells. A RUBY AMULET, equipped, spells out HEAL, FLASH FIRE, SHIELD, DEADEYE, DEATH MIST and PASSWALL.

We hoped this would let a fighter or a thief cast spells. It does not. The spell menu checks the class first, and anyone who is not a caster gets the message "ONLY A MAGICIAN MAY KNOW SPELLS!". It does not help a real caster either. The game password also stores the spell list, and it is entered after the hero passwords, so it writes the list again and the spilled spells are gone. We tested this with the same seven items on ERIN as a caster, followed by a game password that grants only HEAL and FLASH FIRE. After the game started, ERIN knew only those two spells, and the spell byte read 3. A caster gets the full spell list more simply by putting it in the game password.

**Technical details.** The item count is 3 bits, and `$AD35` writes item 7 to record +`$12`, the low byte of the spell mask. We typed a 16-letter code for ERIN, VFFE6ZNBUYSS4OP?, with seven items, the first a RUBY AMULET equipped. The game accepted it, and ERIN's +`$12` read `$BB`. With that spell mask, pressing B on ERIN's turn showed "ONLY A MAGICIAN MAY KNOW SPELLS!" (the class check at bank 6 `$96E3`).

### Detour. Passwords Ignore Who May Use an Item

**In plain words.** Every item lists which classes may equip it. A RUBY SWORD is for fighters only, and a MAGE CLOAK is for casters only. The game only checks this in the equip menu. A password can hand any hero any item already equipped, and the battle code never checks the class either.

**Technical details.** The class mask is item byte +`$14` (1 caster, 2 fighter, 4 thief) and is read only by the equip menu at `$A960`. The same 16-letter ERIN code also gave a thief an equipped MAGE CLOAK (`$9E`, caster only) and an equipped RUBY SWORD (`$B3`, fighter only). The game accepted the code and the items were in ERIN's slots.

**Two of the same kind at once.** A password can also equip two weapons, or two pieces of the same armor, on one hero. We typed AFFE7672ATY? for ERIN, which is two FIRE SWORDs and two HELMETs, all four equipped. The game accepted it and ERIN's armor class went to 8. The game adds the armor value of every equipped item, 2 for each FIRE SWORD and 2 for each HELMET, so doubled armor counts twice. A second weapon does nothing in a fight. The battle code (`$F47B`) takes the first equipped item whose type is weapon and stops there, so only one sword sets the to-hit, damage and number of hits.

### Detour. Copies of One-of-a-Kind Items

**In plain words.** Some items exist only once in the dungeon, lying on one square, such as the FIRE SWORD on floor 10. A password only checks item numbers against the banned list, so a hero can carry two or more of them, and every hero in the party can have their own.

**Technical details.** We typed JFFE9FWZ? for ERIN, which is two FIRE SWORDs (item 49), one equipped. The game accepted it, and ERIN's slots read 49 and 177 (49 + 128 for equipped). Both tests typed the code in the emulator in place of ERIN's real one, starting from frame 2556 of the final movie, and nothing was saved into the movie.

### Detour. Borrowed Number of Hits, and the Unarmed Freeze

**In plain words.** The weapon decides how many hits an attack can have. A hero with no weapon never sets that number, so they borrow it from whoever last attacked with a weapon, hero or not. After a hero with a Ruby Sword attacks, an unarmed hero can get 1 to 3 hits, just as if they held the sword. The game rolls the number of hits and keeps rolling until it gets one the limit allows. If the borrowed limit is too low, no roll can ever succeed and the game rolls forever. Our own crit predictor copied the same roll and froze the same way until we added a safety stop. In the final movie the limit held 2 when the fight began, so an unarmed hero would get one hit and not freeze, but only ERIN attacks.

**Technical details.** The roll at `$E8D9` takes 1 to 4 until the result is below `$7F`, which the weapon sets to its hit value plus 1 (`$F4BC`). Unarmed attackers skip that step, so `$7F` keeps its old value. If it is 0 or 1, the loop never ends.

### Detour. The Sword That Freezes the Game

**In plain words.** The game has two items named PLUS 2 SWORD. The second one, item 17, has a hit value of 0, so the limit becomes 1, and a roll of 1 to 4 can never be below 1. Any attack with it freezes the game. It is not found in the dungeon, and only a password can give it.

**Technical details.** Item 17's hit byte (+`$15`) is 0, so `$7F` = 1. We gave all four heroes item 17 equipped and held A. 1,499 of 1,500 frames were lag frames, and `$7F` stayed 1.

### The Landing-Pad Warp

**In plain words.** A warp was already known on speedrun.com. Flying onto a ring of squares on floor 9 can start the final battle. We worked out why. The game mistakes the number of flying steps left for a "which event" number, and 22 means "final battle". On that floor the final battle is against a weak Barbarian.

**Technical details.** `$F90B` loads the Flight counter `$98` over the event type on a landing-pad ring square (type 21), so 22 gives the final fight against floor 9's group 0 (health 60, defense 20). Confirmed with memory edits. This is the current Wrong Warp route that needs the Flight spell and the walk to floor 9.

### Hunting for Floors 48 and 176

**In plain words.** We found a broken "floor 48" with a square that starts the final battle against a monster with no armor at all. Floor 176 is its mirror (176 = 48 + 128), with the same squares. Getting to either would have worked, and we spent a long time trying every way in. Nothing could reach them.

**Technical details.** Floor index `$2F` (LEVEL 48) square (11,1) reads its event type from the frame counter `$1E`, so stepping on it when the counter is 22 runs event 22. That floor's group 0 has defense 0 and health 88, and never attacks. We tested five ways in.

1. **The item teleport.** The teleport's floor byte is an item number, 0 to 63, or 128 to 191 if equipped. LEVEL 48 needs floor byte 47, which is item 47, and LEVEL 176 needs 175, which is item 47 equipped. Both need item 47.
2. **Banned items.** When a hero password is entered, the game checks each item number against a list of 13 numbers (`$AF33`). They are 38 (ROPE), 46, 47, 48 (SHOVEL), 52 to 57, and 61 to 63. Most of these are not real items. 46, 47 and 52 to 57 are blank entries, and 61 to 63 would read the spell table as if it were items. If any item matches, the game rejects the whole password. The check ignores the equipped flag, so item 47 is refused both ways, and no password can carry it. Item 47 does not exist anywhere in the dungeon either. The level select stops at 16.
3. **Monster overflow.** The spill from too many monsters reaches the floor variable `$35` once the count is 28 or more. But the copy repeats the same 16-byte record, so `$35` always gets byte 5 of that monster record. No allowed group has 47 or 175 there. We simulated every allowed group and count offline and none ended on floor 47 or 175. 4,356 combinations read the console's hardware registers and cannot be simulated, and those also wreck the game's memory. The sweep in the emulator (counts 24 to 40) found nothing either.
4. **Teleporters that read the screen picture.** On some broken floors, a square's event is read from the memory that holds the 3D view of the corridor ahead (a 14 by 14 grid of picture tiles at `$300`). Whatever tile numbers are being drawn become the event's type and destination. One works. LEVEL 18 square (0,9), entered facing west, prints "TELEPORTER ACTIVATED!" and sends the party to LEVEL 80. But the view only ever uses certain tile numbers, and 47 and 175 are not among them. Other squares read the text and number buffers (`$400`, `$500`). A teleport to 47 would need a 2 followed by the code for "/", and those buffers never hold that and do not change while walking.
5. **Neighboring floors.** We checked LEVEL 46 and 50 (and their mirrors 174 and 178) for stairs or teleports to 48 or 176. None exist, their memory-reading squares cannot hold the right bytes, and stepping on six of those squares in the emulator did nothing.

In all, 152 of the 256 possible floor numbers turned out to be unreachable, including 48 and 176.

### The Breakthrough. Floor 144

**In plain words.** While checking why floor 176 looked exactly like floor 48, we noticed the game's floor numbers wrap around after 128. So floor 144 is a perfect copy of the final floor. The critical-hit switch-off only checks for the real final floor's number. On the copy, a thief's critical hit works, and 255 damage beats the Serpent's 250 health.

**Technical details.** Every floor table uses 2 × floor in one byte, but `$EDEE` compares `$35` to `$0F` exactly. An equipped HELMET is item 15 + 128 = 143 = `$8F`, so the existing teleport only needed the helmet equipped. A memory edit confirmed the fight starts with the Serpent at 250 health.

### Putting It Together

**In plain words.** For the final run, I asked for the shortest possible passwords. The teleport carrier and the hero who lands the final blow had to be thieves, and leaving out a caster made the game password three letters shorter, so I made the whole party thieves. Then I had to weigh letters against luck. A silver sword makes a thief's hits land about 79% of the time instead of 6%, and it avoids the borrowed-hits freeze, but it adds two letters to that hero's password. I gave a sword to one hero, ERIN, and left the others empty-handed. I kept IAGO in the usual first slot as the teleport carrier.

Then I typed the five passwords, turned, stepped onto the teleport, turned again and walked into the Serpent. With the crit predictor on screen, I let the battle brute-forcer search the fight. It found the two presses the movie uses. ERIN's first attack misses, and ERIN's second turn is the critical hit that kills the Serpent. Initiative at the start of the fight was IAGO 45, MASK 47, AJAX 42, ERIN 58 and the Serpent 50, so ERIN acted first and, after dropping to 53, again.

One version of the fight made the Serpent drop a MAGE CLOAK. An item drop adds a message that has to be closed before the ending, which makes the whole run longer, and the drop is decided by the same dice as everything else. An earlier brute-force search found a single A at frame 4382 that kills the Serpent on frame 4383, 4 frames sooner. I took the version that is 4 frames slower in the fight, because the rolls play out differently and no item drops. In the final movie ERIN's slots hold only the silver sword after the fight, so the item message never appears. After that I closed the reward and ending messages to reach the congratulations screen. The finished movie is [6203]{.frames fps=60.0988} frames, about 1 minute 43 seconds, after 18,677 rerecords and 96 saved branches.

**Technical details.** With no caster the game password is 11 letters (RF9??2JPWAS). Its first three letters stay `$17`, `$0B`, `$06` by tuning the fight and lock bits and the gold byte. The codes in entry order are IAGO QMMNXPZBTW (10), MASK Z443IB (6), AJAX U334IB (6), ERIN AFFEARG? (8) and the game code (11). That is 41 letters, against 46 if every thief carried a sword. Every thief has stats 20/20/20 and life 31. After the codes come Left at 3889, Up at 3902 (teleport), A at 4176, Right at 4197, Up at 4210 (fight starts), Up+A at 4371 (ERIN misses), A at 4386 (ERIN's critical), then A at 4543, 4589, 6031, 6088, 6145 and 6202 through the messages. The drop is a 1 in 5 roll from floor 16's list (bank 6 `$B487`), made when the last reward message closes, so shifting the fight by a few frames changes it.

### Other Bugs We Found

These bugs turned up in our research but are not used in the run.

- **Spell level is never checked.** A caster of any level can cast any spell their spell list allows, and the game password can set that list. A level 1 caster can cast THUNDER or CRYSTALLIZE.
- **Spells in the wrong place do nothing.** An attack spell cast outside battle, or PASSWALL cast in battle, does nothing and uses no spell points.
- **Healing past the wraparound.** HEAL and REGENERATE misbehave on a hero whose health has already wrapped above its maximum (see [the health wraparound detour](#detour-the-health-wraparound)). REGENERATE can also wrap 255 to 0 and then up to the maximum.
- **Free wins.** LEVEL 35 and LEVEL 46 have monsters that start at 0 health, so their fights end as soon as they start.
- **Monsters from the password.** LEVEL 53 reads its monster records from the letters typed in the password, so what it fights depends on the code that was entered.

## Credits

- CoolHandMike ran the movie, assembled the route and tested it.
- The disassembly, password tools and Lua scripts were made with Claude, an AI assistant, under CoolHandMike's direction.
- The landing-pad warp was already known (speedrun.com), and its cause was explained during this research.
- Gyre's RAM map is in TASVideos forum topic 5572.
