<!-- Swords and Serpents (NES) TAS submission notes, landing pad Barbarian route, written for toolassisted.run formatting -->

:::toc
:::

## Summary

# Human Written Notes 
This exploits an bug known in the community as "Wrong Warp" so I decided to just keep the bug name even though it is not what is going on. If anything it should be "game end glitch" or perhaps "event manip"?  The new information for speedrunners in this game is how this bug exactly works which also decreases the known best times. By casting Flight as soon as it is acquired it means far less actions are needed at the very end of the game to get the counter down to the right event number. By turning in place in the final teleport landing pad area it also skips a message event right before the correct final battle event. 

I have to say that trying to do these fights without a bot is a miserable experience. After trying to do it by hand had Claude write some various scripts and after a couple iterations of scripts it was able to get something that worked pretty decently. The main points are to not give the enemies any turns and to prioritize trying to get critical hits.

Two spells are acquired The spell Passwall allows the party to go through most walls, but not all. Flight allows the party to go over traps normally but interacts strangely with that teleport landing pad as described below.  

Main route is to book it to get those two spells, use Flight asap, then go back up a floor to hit a hidden teleport tile.  That tile cannot be accessed with Passwall from the right so you have to come in from the top.  Then that teleports you to the floor with the buggy teleport area. Fight the Barbarian which acts as the last boss and when defeated the game ends. 

I made a previous submission which makes use of specially crafted passwords to immediately warp to a mirror floor of 16, and then critical hit the serpent boss.  There are extensive notes on the game and mechanics here: https://toolassisted.run/runs/M100206/

The scripts used for this are attached to the submission.

Now for the AI gen description about the glitch which I separated into plain language and then a technical section but still understandable by a person.

-----

This run beats Swords and Serpents (NES) without passwords by starting the game's final battle early. On floor 9, a bug in the landing pad lets the party, while flying, pick which event a square runs. The run picks event 22, the final battle. On floor 9 that battle is against a Barbarian instead of the Serpent. One thief critical hit kills the Barbarian, and the game then plays the ending as if the Serpent had been beaten.

## What Happens, in Plain Language

**The goal of the game.** Swords and Serpents is a dungeon with 16 floors. The last boss, the Serpent, waits at the bottom. Beating the Serpent ends the game. This run never goes near the Serpent.

**Flying.** One of the party's spells is FLIGHT. It lets the party fly for 100 actions. Every step forward, every step back, every turn left or right and every battle round uses up one action. The game keeps count of how many flying actions are left.

**The landing pad.** Floor 9 has a small walled-off room called the landing pad. A sign outside warns that there is no escape from what lies behind the wall. The only way in is the PASSWALL spell, which walks the party through a wall. The middle square of the room is the pad itself. The eight squares around it form a ring. Normally, stepping onto the ring pulls the party to the middle. While the party is flying, the ring is supposed to do nothing.

**The mistake.** When the party steps onto a ring square while flying, the game checks the flight count to decide to skip the pull. Then it carries on as if the flight count were the number of the event to run on that square. The game has a numbered list of event kinds, and number 22 is "start the final battle". So if exactly 22 flying actions are left at the moment the party steps onto a ring square, the final battle starts.

**Burning off actions.** The party flies into the ring with far more than 22 actions left. It burns them off by turning in place, since every turn uses one action. When the count is right, one step onto a ring square starts the final battle.

**Why a Barbarian.** The final battle uses the first monster group of whatever floor the party is on. On floor 16 that is the Serpent. On floor 9 it is a Barbarian, with 60 life instead of the Serpent's 250. The game does not check who the monster is. Winning the final battle plays the ending no matter what.

**The kill.** The Barbarian is still too tough to beat the normal way in a short fight. Thieves have a special power, the critical hit. When a thief's hit lands, there is a small chance it does 255 damage, more than enough to kill the Barbarian at once. Whether an attack hits, and whether it is a critical, depends on the exact frame each button is pressed. A script searched those frames and found a fight where MASK's second attack is a critical.

**What the script controls.** The Barbarian always acts first, and several times, because its speed in battle (its initiative) is far above the party's. The script cannot change that. What it can change is the dice. It tried pressing the step into the battle on each of 60 different frames, and every combination of attack styles for the party's first three turns. When none of those worked, it moved one earlier menu press by one frame. That gave the whole battle new dice, and the search was run again.

## Technical Description

### Reading the Numbers

- A number with `$` in front is hexadecimal (base 16). `$0F` is 15, `$16` is 22 and `$FF` is 255.
- A byte is one memory slot and holds a number from 0 to 255.
- RAM is the console's working memory, and a RAM address such as `$98` names one byte of it. ROM is the cartridge's fixed program and data, which nothing can change.
- An address like `$F907` in the ROM is where a piece of the game's program sits. Lines of 6502 assembly below show what the program does there, with an explanation after each.
- The floor index is the level shown on screen minus 1. Floor 9 is index 8, and floor 16 is index 15 (`$0F`).
- Squares are (x, y). The x number counts east from 0 to 15 and y counts north from 0 to 15.

### 1. How Flight Is Counted

**What it means.** FLIGHT sets a counter to 100, and nearly every action takes one off.

Casting FLIGHT stores 100 in RAM `$98`. The routine at `$C88E` subtracts 1 from it on every step forward, every step back, every turn (counted when the button is let go) and once per battle round. PASSWALL steps do not count it down. The counter is only read in three places, and only one of them, the landing pad check, matters here. Normal teleports and stairs ignore it.

The count drops before the game looks at the new square's event. So the value the event code sees is the value after that step.

### 2. The Landing Pad

**What it means.** It is a 3 by 3 room on floor 9 that only PASSWALL can enter.

The room is squares (6,12) to (8,14). The middle square (7,13) runs event 17, which gives 1,000 experience points the first time and later sends the party to (11,4). The eight squares around it are event type 21 (`$15`), a teleport to the middle that then runs the middle's event. The walls into the room are plain on the west and south sides, which PASSWALL can pass, and solid (value 9) on the north and east sides, which it cannot.

### 3. The Bug in the Event Code

**What it means.** The program overwrites "which event is this" with "how much flight is left", then keeps using it as the event number.

| Address | Instruction | What it does |
| --- | --- | --- |
| `$F907` | `CMP #$15` | Is this square event type 21, the ring? |
| `$F909` | `BNE $F91D` | If not, go check the other event types |
| `$F90B` | `LDA $98` | Load the flight counter, which replaces the event type |
| `$F90D` | `BNE $F91D` | If flying, skip the pull to the middle |
| `$F91D` | `CMP #$17` | Keep comparing, now with the flight counter |

In plain words, the program holds one number at a time in a slot called A. At `$F90B` it puts the flight counter into A to see if the party is flying, which throws away the event type that was there. When the party is flying it jumps ahead to `$F91D`, the code that checks for event types 22, 23 and 24. That code now compares the flight counter instead.

| Flight count after the step | What happens |
| --- | --- |
| 22 | Event 22, the final battle, against one monster of the floor's first group |
| 23 | Event 23, the BACK/FORTH puzzle from floor 10. It shows "FORTH!" and nothing else |
| 24 | Event 24, a floor 16 teleport that needs other conditions, so nothing happens |
| Any other value | Nothing happens |

When the count reaches 0 the party is no longer flying, and the ring pulls the party to the middle as normal.

### 4. Why the Final Battle Ends the Game

**What it means.** Event 22 does not check where it is, so winning it plays the real ending.

Event 22 starts a battle with one monster from group 0 of the current floor. On floor 9 that is the Barbarian, with 60 life, 20 defense and 17 to-hit. Winning event 22 jumps to the ending at bank 4 `$A4F8`, the same code that runs after the Serpent. The run checked this with memory edits, by setting the flight count to 23 on a ring square and stepping once. The Barbarian battle started, and with the battle skipped by a test-only memory edit, the ending and the new character codes appeared.

### 5. Getting the Count to 22

**What it means.** Turning in place uses up flight without moving, so the party spins until the count is right.

The party flies in with PASSWALL, which does not use a flight action, and stands on a ring square. While flying, the ring does nothing for any count other than 22, 23 and 24, so the party can stand and turn there safely. Each turn takes one off the count. When one more step will make it exactly 22, the party steps onto the next ring square and the battle begins.

### 6. The Critical Hit

**What it means.** Only thieves can crit, and the crit is a fixed 255 damage, which kills the Barbarian outright.

After a thief's hit lands, the damage code at `$ED85` checks three things at `$EDEE`. The class is 2 (thief), the floor index is not exactly `$0F` (floor 16), and a random number from 0 to 255 is below the thief's agility. If all three hold, the damage is 255. Floor 9 passes the floor test. The kill check (`$E918`) needs damage of at least the monster's life, 255 against 60.

MASK, the only thief, has agility 13. So a hit that lands is a critical only 13 times in 256. A hit also has to land first, against the Barbarian's defense of 20.

### 7. Initiative, or Why the Barbarian Always Goes First

**What it means.** Every round each fighter gets a speed number, and the Barbarian's is far higher than anyone in the party can get.

At the start of each round (`$E5FD`) the game adds 1 to 6 to a round counter `$77` (up to 10). Each monster gets a roll of 0 to 9, plus byte 3 of its record, minus `$77`. Each hero gets a roll of 0 to 9, plus agility, plus other stats and weapon bonuses, minus any lost life. The highest value acts next, and acting takes 5 off it. The Barbarian's record byte is 40, so it starts round 1 at 40 to 49, while the party starts at about 10 to 25. It acts several times before anyone in the party does. In this run the party's first turn comes 271 frames after the step into the battle.

### 8. Luck Manipulation

**What it means.** The dice depend on the exact frame of each button press, and a script tried the frames to find a quick critical.

The random-number code at `$DAE8` adds a frame counter (`$1E`, 0 to 59, ticking once per frame) to four bytes (`$A2` to `$A5`) in a chain and returns the last one. Those bytes only change when the game rolls. So a press one frame later changes what every later roll gives.

Two findings shaped the search.

- **Walking and turning do not roll.** Turns never roll. Steps onto event squares, including the ring, skip the random-battle check, so they do not roll either. While the party waits on the ring, the dice bytes stay the same, and only the frame counter moves. Waiting longer before the step into the battle therefore gives only 60 different battles, one for each value of the frame counter.
- **The last roll before the battle.** In this movie the last roll before the battle comes from the message window after the A press on frame 21013. Message windows draw a random border, which rolls the dice once per frame while they open. Pressing that A one frame later moves every one of those rolls to a different frame counter value, which gives the whole battle new dice.

The Lua search (Ctrl+Shift+L) starts paused on the square before the battle. For each of the 60 frames it can press Up on, it plays every choice (nothing, A, Up+A, Down+A) on the party's first three turns. On the last of those turns it only plays the attack itself, because the damage lands on the next frame. It keeps the earliest frame on which the Barbarian dies.

| Delay on the A at 21013 | Result over 60 Up frames |
| --- | --- |
| 0 frames | No kill in the first three party turns |
| 1 frame | Kill on frame 21921. Up on 21621, A on 21892, then A on 21921, MASK's second attack, a critical |
| 2 frames | No kill |
| 3 frames | No kill |
| 4 frames | Kill on frame 22059, slower |

### 9. Lua Tools

The scripts draw over the padded screen space next to the game in Chimera.

- **ss_rng** shows the dice bytes `$A2` to `$A5`, the frame counter, the next 8 rolls, and the first roll for each of the next 8 frames.
- **ss_events** shows the event on the square ahead and behind. On the landing pad ring it shows what the flight count would trigger.
- **ss_crit_predictor** and **ss_initiative** show the coming attack results and turn order in battle.
- **Ctrl+Shift+L, the last enemy crit search**, tries the step into the final battle on every frame counter value and the party's first three turns, and writes the fastest kill into the movie.

## Credits

The landing pad warp was already known to the speedrunning community on https://www.speedrun.com/swords_and_serpents/forums/gsa6t. 

peraxel's tas video which I used as a reference:
https://www.youtube.com/watch?v=UCZyPNC9Qdw

Various other sources also mentioned in here: 
https://toolassisted.run/runs/M100206/
