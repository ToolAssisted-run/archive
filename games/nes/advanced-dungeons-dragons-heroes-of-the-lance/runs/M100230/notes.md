This movie (5:34.70) is 73 frames faster than [our previous TAS](https://toolassisted.run/runs/M4252/).

The previous TAS had no major flaws in planning. The optimization improvements are mostly from better PRNG manipulation and movement during enemy combat, spread throughout the run.

The RTA speedrun record shows 4:57.067, but this run would be 4:33.932 using that timing.

**AI-written explanation:**

Under standard NTSC NES timing (approximately 60.0988 frames per second), the full FM2 movie file of this TAS of *Advanced Dungeons & Dragons: Heroes of the Lance* is **20,115 input frames** long, or **5 minutes and 34.698 seconds**, ending on **frame 20,114** with the final required button press to advance the ending sequence into the final credits screen. Compared to the previous TAS, which runs **20,188 input frames** (**5 minutes and 35.913 seconds**), this TAS is **73 frames**, or **1.215 seconds**, faster.

The last actual gameplay input happens much earlier, on **frame 16,996** (4 minutes and 42.801 seconds), with a single tap of Select to close the Camp Menu after picking up the Disks of Mishakal—also **73 frames** ahead of the previous TAS's last gameplay input at frame 17,069. From there, the vault countdown finishes automatically and triggers the Good Ending sequence at **frame 17,721** (4 minutes and 54.864 seconds, versus 17,794 in the previous TAS), followed by three mandatory single-frame A presses on frames **18,492**, **18,508**, and **20,114** to advance past the Congratulations screen, the Score screen, and the Ending Epilogue scroll into the final credits.

Under human real-time speedrun timing—which starts when the player first gains control of Goldmoon at frame 1,225 and stops when control is lost after collecting the Disks at frame 17,688—this TAS finishes in **16,463 frames**, or **4 minutes and 33.932 seconds** NTSC. That beats the previous TAS's speedrun-timed mark of 4 minutes and 35.147 seconds (16,536 frames) by 1.215 seconds, and sits **23.135 seconds** ahead of the human real-time world record of 4 minutes and 57.067 seconds.

Both runs experience **81 lag frames** through the Good Ending trigger and **87 lag frames** across the complete movie, yet Goldmoon finishes with **8 out of 19 hit points** in this TAS versus **5 out of 19** in the previous TAS. Every room and ending transition was also verified across all 17 possible Sprite-0 hardware latch timing offsets (-4 through +12), passing 17 out of 17 tests from power-on through the final credits.

Before walking through the run chronologically, it helps to understand five hidden rules inside the game's code. Once you see how the engine works, every brief pause, sudden crouch, or intentional hit in this TAS makes immediate sense.

**The Hidden Rules Inside the Game Engine**

*Rule 1: The Three-Out-of-Eight Movement Rhythm*

Goldmoon does not move forward on every frame. Inside the NES code, the player movement routine only executes on three frames out of every eight—phases 0, 3, and 5 of an eight-frame cycle. On the other five frames, horizontal movement is skipped completely. Holding Up plus Left or Up plus Right puts Goldmoon into a full-speed run that shifts her 2 pixels on each active tick, yielding an exact top speed of **0.75 pixels per frame** (150 pixels every 200 frames).

Holding pure Left or Right without Up puts Goldmoon into a slow-walk at roughly **0.50 pixels per frame**. Even brief slow-walking bleeds real time: the previous TAS lost 54 frames to slow-walk across the run while adjusting spacing near enemies. Eliminating almost all slow-walk is one of the defining improvements of this TAS.

Inspecting the movement code also explains why Goldmoon leads the party from start to finish. Seven of the eight heroes share the exact same 0.75 pixels-per-frame top speed, while the lone exception is throttled to *half* speed (0.375 pixels per frame). Nobody can outrun Goldmoon, and she is the only party member allowed to wield the Blue Crystal Staff needed to one-shot the final boss.

*Rule 2: Why Jumping Is Slower Than Running — Except at Doors*

Jumping looks fast, so players often assume chaining jumps saves time. In reality, a jump moves Goldmoon **38 pixels over 51 frames** (**0.7451 pixels per frame**), and the brief recovery between jumps drops chained jumping to roughly 0.72 to 0.74 pixels per frame—strictly slower than continuous running.

This TAS jumps for only two reasons. First, because the game's jump animation is a low forward dive, jumping actually lowers Goldmoon's hitbox so she passes safely under high enemy swings. Second, jumping enables the **Jump-Into-Door** technique. Normally, entering a doorway or staircase requires standing in front of it and holding Up or Down for **41 to 42 frames** until an internal hold timer fills up. However, the controller routine still increments that hold timer *while Goldmoon is jumping*. Starting a jump exactly 38 pixels before a doorway's edge and holding straight Up or Down for all 51 frames moves Goldmoon toward the door at nearly full speed while secretly charging the door timer. The moment she stands up inside the doorway zone, the door triggers just 3 to 5 frames later, saving **32 to 35 frames** at every doorway.

*Rule 3: The Global Clock and Cross-Room Coupling*

The NES never resets its master frame counter when you change rooms. The eight-frame movement rhythm, enemy decision cycles, and the pseudo-random number generator all march forward continuously across room boundaries. Saving two frames in one room shifts the global clock by two frames in the next room, which can alter when an enemy swings or whether a dart trap fires. Because of this butterfly effect, whenever a room required a pause, crouch, or hit, this TAS tested delaying the *previous* room's exit by 1 to 15 frames to verify whether shifting global phase unlocked a faster combined time or saved health.

*Rule 4: Asymmetric Enemy AI*

Most melee enemies—Human Warriors, Aghar (Gully Dwarves), Baaz Draconians, and Trolls—share a deterministic AI lookup table based on the horizontal distance to Goldmoon in 2-pixel buckets. Crucially, **that table is asymmetric**. Approaching from the *right* side includes a distance bucket (12 pixels away) that triggers a high swing, which Goldmoon can jump underneath untouched. Approaching from the *left* side has no high swing entry at all—only mid swings and low sweeps that hit a jumping player.

Passing a melee enemy from the left therefore requires one of three solutions: a brief **bait-pause** (stopping just out of range so the enemy whiffs, then sprinting past during recovery), a **Single-Hit Jump-Cancel** (taking one late hit near the end of a jump so the 9-frame knockback animation cancels the jump's recovery behind the enemy), or killing or freezing the enemy when no clean gap exists.

*Rule 5: A Mathematically Unbreakable 32-Room Route*

The dungeon map contains 83 rooms. A shortest-path search across all 83 rooms confirms that this 32-room sequence is the unique shortest legal path. Disassembly of the collision code also confirms that neither a pit skip in the opening room nor wall-clipping is possible. Every frame saved in this TAS comes purely from sharper movement, smarter enemy manipulation, tighter spell usage, and cleaner menuing.

**Boot, Title Screen, and Opening Story Crawl (Frames 0 to 1,225)**

Both this TAS and the previous TAS complete the boot sequence, title screen, and nine-page story crawl in **1,225 frames** (20.383 seconds NTSC, 11 lag frames). Start is pressed on frames 650 and 652 to trigger the 130-frame fade into the story crawl. Each of the nine story pages is bounded by unskippable fade-in and fade-out timers; pressing A on frame 0 of each input polling window clears all nine pages in the mathematical minimum of 409 frames.

The first speedrun trick happens before gameplay starts. During the 34-frame New Game initialization routine, the game clears the directional hold timer to zero on frame 1,193. On **frame 1,194**, this TAS starts holding Up continuously while the screen is still black, pre-charging the door timer before Goldmoon even appears.

**Level 1: The Upper Ruins (Rooms 1 through 6)**

Level 1 takes Goldmoon through six rooms in the upper ruins of Xak Tsaroth before descending to Level 2.

*Chronological Walkthrough of Level 1*

**Room 1** lasts just **11 frames**. Because Up was held starting at frame 1,194 during the load screen, Goldmoon's door timer fills almost instantly upon gaining control at frame 1,225, saving 32 frames over an uncharged 43-frame door entry.

**Room 2** takes **409 frames** hitless, saving **2 frames** over the previous TAS. Running left toward a Human Warrior means approaching from the favorable right side. Where the previous TAS burned 21 frames slow-walking to space the high swing, this TAS performs a **9-frame crouch** (frames 1,297 to 1,305) before jumping cleanly underneath him. Exhaustive testing confirmed that crouching for 0 to 8 frames fails against the warrior, proving this brief pause is strictly required.

**Room 3** takes **334 frames** and saves **3 frames**. Running right into a Human Warrior from the left leaves no high swing to duck under, and staggering him with a standing attack would cost 32 frames. Instead, this TAS uses a **10-frame Up pause** followed by a **Single-Hit Jump-Cancel**: taking one late hit (dropping health from 19 to 18) triggers a 9-frame knockback that cancels the jump's tail behind the warrior, beating a hitless stagger by 11 frames.

**Room 4** delivers Level 1's biggest save at **180 frames** hitless—**13 frames faster** than the previous TAS. An Aghar guards the return shaft from the left. Rather than stopping for a 32-frame crouch-attack like the previous TAS did, this TAS holds Up for a **17-frame bait-pause** just outside the Aghar's reach, making it whiff at empty air before Goldmoon immediately executes a Jump-Into-Door untouched.

**Room 5** returns to the eastern half of the entrance hall against a Bozak Draconian, finishing hitless in **561 frames** (tied with the previous TAS). A 1-frame pre-idle and tighter crouch-dodge cut slow-walk down to 3 frames instead of 8 before jumping into the exit.

**Room 6**, the Level 1 descent room, takes **179 frames** hitless. Tighter alignment hits the exact left doorway edge (world X 304) one movement tick earlier, saving **1 frame**.

*Level 1 Whole-Level Comparison*

Across all six rooms of Level 1, this TAS finishes in **1,674 frames** (27.854 seconds NTSC) versus **1,693 frames** (28.170 seconds NTSC) in the previous TAS—a **19-frame** (0.316-second) improvement while matching its **18 out of 19 hit points**. The gains come from eliminating slow-walk adjustments and skipping the 32-frame Aghar stagger in Room 4. Cross-room boundary sweeps across all six rooms confirmed that exiting Level 1 at frame 2,899 is globally optimal.

**Level 2: The Mid-Dungeon and Fire-Trap Hall (Rooms 7 through 16)**

Level 2 is the longest section of the run, spanning ten rooms packed with long corridors, dart traps, spectral enemies, a lethal fire-and-acid trap hall, and a four-pit descent gauntlet.

*Chronological Walkthrough of Level 2*

**Room 7** opens with a mandatory **187-frame floor-descent cutscene** (dismissed with a single B press at frame 3,053). A tiny **1-frame Down input** at frame 3,086 shifts the phase alignment so the awaiting Troll whiffs completely, clearing the room hitless in **471 frames** (tied with the previous TAS).

**Rooms 8 and 9** showcase a clever cross-room random number manipulation. Room 9 contains a **Dart Trap** that fires whenever the bottom four bits of the game's pseudo-random counter hit 0 or 5. Arriving there naively forces either a dart hit or a painful wait. However, whenever Goldmoon takes damage, the damage routine runs an extra loop that jumps the random counter forward by 7. In **Room 8**, this TAS deliberately pauses for **18 neutral frames** to take one intentional hit (dropping from 18 to 15 hit points), spending **3 extra frames** in Room 8 (1,625 frames versus 1,622 in the previous TAS) to bump the random counter from hex 2F to 36. Paired with a 10-frame post-stairs neutral pause in **Room 9**, Goldmoon **skips both darts completely**, finishing Room 9 hitless in **678 frames** (tied with the previous TAS, and 5 frames faster plus 1 hit point healthier than optimizing Room 9 in isolation).

**Room 10** immediately cashes in, finishing hitless in **375 frames**—**8 frames faster** than the previous TAS. A crisp **16-frame Up bait-pause** glides past the patrolling Spectral Minion without taking the hit that slowed down the previous TAS.

**Room 11** is an enemy-free sprint and Jump-Into-Door at the mathematical floor of **355 frames** (tied).

**Room 12** clears a Bozak Draconian hitless in **572 frames** (tied). Starting movement 1 frame later, combined with a crouch-dodge and a 1-frame Up micro-pause, avoids both potential hits cleanly.

**Room 13** delivers the single largest room save of the entire run: **1,193 frames**, beating the previous TAS by **16 frames** while exiting **1 hit point healthier** (14 versus 13). First, a **17-frame Up bait-pause** clears a Human Warrior hitless, skipping an entire 51-frame jump used by the previous TAS. Next, a **1-frame Up micro-pause** reduces a Spectral Minion's double-hit into a single 1-point graze. Finally, this TAS starts the exit Jump-Into-Door 6 pixels tighter (at world X 856 instead of 862).

**Room 14** is the tactical centerpiece of the run—the **Fire-Trap Hall and Spell Setup**—completed hitless in **595 frames** (**1 frame faster** than the previous TAS). Ahead lies a roaring floor trap of fire and acid followed by a dart trap. Running through unprotected would drop Goldmoon to 4 hit points or less, triggering an automatic party-leader swap to Riverwind—disaster for the run, since Riverwind cannot wield the Blue Crystal Staff against Khisanth.

Goldmoon solves both this hallway and Level 3's dragons in a single Camp Menu visit. First, she casts **Protection**. Inside the damage code, Protection halves the number of hits registered using a binary right-shift. Because the fire-and-acid trap registers 1 hit at a time, integer division rounds 1 divided by 2 down to **0 hits**, granting **100 percent immunity** to the flames while carrying over into the next room. Second, she readies **Hold Person** so it can be cast instantly in Level 3 without ever reopening the Camp Menu.

The menu execution itself is heavily optimized: pre-holding inputs during the room fade, buffering cursor presses during state transitions, and exploiting a quirk where closing the Camp Menu **snaps Goldmoon 16 pixels leftward** (from world X 238 to 222) in the exact direction she needs to run. A **5-frame random-number wait** afterward silences the dart trap so she crosses flames and darts completely untouched.

**Room 15** takes **561 frames** hitless (**3 frames faster** than the previous TAS). With Protection still active, timing Jump 1 cleanly over a Baaz Draconian puts Goldmoon 6 pixels ahead, letting her sprint straight past a Hatchling Black Dragon without the second jump needed by the previous TAS.

**Room 16**, the Level 2 descent room, is an enemy-free four-pit gauntlet cleared with five chained jumps and a Jump-Into-Door right on the edge of the fourth pit (world X 56), hitting the mathematical floor of **569 frames** (tied).

*Level 2 Whole-Level Comparison*

Across all ten rooms of Level 2, this TAS finishes in **6,994 frames** (1 minute and 56.375 seconds NTSC) versus **7,019 frames** (1 minute and 56.791 seconds NTSC) in the previous TAS. That saves **25 frames** (0.416 seconds) in Level 2 and extends the cumulative lead to **44 frames** (0.732 seconds), while exiting 1 hit point healthier (**14 versus 13**) with an identical 23 lag frames. Cutting unnecessary jumps and hits in Rooms 10, 13, and 15—backed by the Room 8–9 RNG setup—drove the entire gain.

**Level 3: The Lower Temple Approach (Rooms 17 through 30)**

Level 3 is a 14-room descent to Khisanth's lair filled with hard-hitting Giant Spiders, Trolls, Wraiths, and Hatchling Black Dragons, where protecting Goldmoon's health prevents an unwanted swap to Riverwind.

*Chronological Walkthrough of Level 3*

**Room 17** opens with the mandatory **187-frame floor-descent cutscene** from Level 2 to Level 3, followed by a clean sprint and Jump-Into-Door past a Giant Spider in **460 frames** hitless (tied).

**Room 18** puts the pre-readied **Hold Person** spell to work immediately. Casting Hold Person takes 35 frames and fires a slow projectile that freezes a Hatchling Black Dragon solid, clearing the room hitless in **452 frames** (tied).

**Rooms 19, 20, and 21** are pure running sprints past a Giant Spider, a Troll, and a Wraith, hitting the mathematical floors of **313 frames**, **126 frames**, and **244 frames** respectively—all hitless and tied with the previous TAS.

**Room 22** saves **8 frames**, finishing in **646 frames** versus 654 while keeping Goldmoon 1 hit point ahead (13 versus 12). After passing a Giant Spider hitless, a **5-frame Up micro-pause** and a clean Single-Hit Jump-Cancel behind a Human Warrior beat the previous TAS's slower crossing.

**Room 23** uses a **6-frame Up pause** and a Jump-Cancel behind a Troll (taking a 3-point hit, dropping from 13 to 10 hit points versus 9 in the previous TAS), finishing in **537 frames** (tied).

**Room 24** slips past a Giant Spider and a Spectral Minion hitless in **148 frames**, saving **2 frames** by initiating the Jump-Into-Door one movement tick earlier (from world X 330 to the exact left edge at 368).

**Room 25** saves **6 frames** against a second Hatchling Black Dragon, finishing hitless in **361 frames** versus 367. Because the Hold Person projectile travels slowly and the dragon only checks for spell impact on an 8-frame vulnerability cycle, this TAS casts Hold Person at frame 12,942 and waits cleanly for **29 frames** holding Up. That spacing freezes the dragon on its earliest possible cycle at frame 13,034, eliminating the 10 frames of slow-walk stutter from the previous TAS.

**Room 26** clears a short connector past a Troll and a Wraith at the mathematical floor of **182 frames** hitless (tied).

**Room 27** saves **5 frames** (**833 frames** versus 838) while creating a **3-hit-point swing**. An **11-frame Up pause** slips past a Human Warrior untouched. Ahead, a 1-hit-point Giant Spider blocks the corridor completely; rather than taking damage like the previous TAS (which dropped from 9 to 7 hit points), this TAS taps a **1-frame crouch-attack** (32-frame animation) to kill the spider cleanly, keeping Goldmoon at 10 hit points.

**Room 28** clears another Giant Spider chamber hitless at the mathematical floor of **303 frames** (tied).

**Room 29** traverses a long hallway past a Wraith and a Troll in **945 frames** (tied). Goldmoon passes the Wraith untouched, then uses a **14-frame Up pause** to slip behind the Troll on a single 2-point hit (8 hit points versus 6 in the previous TAS) without needing an extra mid-room jump.

**Room 30**, the Khisanth Antechamber, produces one of the cleverest optimizations in the entire TAS: **486 frames** hitless, saving **8 frames** over the previous TAS (494 frames) and finishing with **8 hit points** versus 5. Goldmoon clears the first Troll hitless with a **19-frame Up bait-pause** and a jump. The second Troll spawns directly over the exit doorway (world X 67 to 75). The fastest possible spell-less bait-and-jump past that door-camping Troll takes 497 frames. Instead, this TAS casts **Hold Person** at frame 15,696—still readied from Room 14—freezing the Troll in place and walking straight into the boss door **11 frames faster** than any spell-less strategy.

*Level 3 Whole-Level Comparison*

Across all 14 rooms of Level 3, this TAS finishes in **6,036 frames** (1 minute and 40.435 seconds NTSC) versus **6,065 frames** (1 minute and 40.917 seconds NTSC) in the previous TAS—saving **29 frames** (0.483 seconds), the largest level gain of the run, and extending the cumulative lead to its final **73 frames** (1.215 seconds). Both runs have 29 lag frames in Level 3, but this TAS enters the boss fight 3 hit points healthier (**8 versus 5**).

**The Finale: Khisanth's Lair and the Disks of Mishakal (Rooms 31 and 32)**

The finale consists of the one-shot dragon fight in Room 31 and the Disks retrieval and automatic ending in Room 32.

*Chronological Walkthrough of the Finale*

**Room 31 (Khisanth's Lair)** takes **574 frames** (5 lag frames), tying the previous TAS. After a 56-frame room load, Goldmoon runs right for 161 frames (world X 216 to 336) to trigger Khisanth's 8-frame reveal (which causes 3 lag frames). Instead of the six-press button mashing in the previous TAS, holding Right plus B cleanly for 14 frames fires the **Blue Crystal Staff** blast on the earliest possible frame (**frame 16,168**).

Firing immediately is mathematically optimal: the staff blast travels **8 pixels every 8 frames** (**1.00 pixel per frame**), strictly faster than Goldmoon's **0.75 pixels-per-frame** run speed. Running closer before shooting would only delay impact. The blast flies for 81 frames (11 ticks, X 104 to 192), striking Khisanth's X 186 hitbox at **frame 16,249** for an instant kill. (As a fun quirk discovered during testing, facing *left* and pressing Down plus Left plus B bypasses the boss-room upward-aim override and shoots straight into the floor, somehow killing Khisanth offscreen 86 frames later—8 frames too slow for the speedrun, but a funny bit of NES hitbox trivia.) During the mandatory **254-frame death animation**, Goldmoon runs right to carry screen X 176 directly into Room 32 at zero cost.

**Room 32 (The Mishakal Vault and Ending)** takes **1,218 frames** (3 lag frames), tying the previous TAS and sealing the **73-frame record** at **frame 17,721**. After a 32-frame load and a 302-frame walk to the Disks pickup zone, Goldmoon opens the Camp Menu on the earliest frame (**frame 16,835**) and takes the Disks of Mishakal at **frame 16,942** (flipping the inventory flag from hex 2B to 84 to guarantee the Good Ending).

A hidden **960-frame vault timer** counts upward throughout Room 32, but **freezes whenever the Camp Menu is open**—meaning every frame spent in the menu delays the ending one-for-one. Pressing Select on **frame 16,996** closes the Camp Menu on the earliest legal frame, completing the final gameplay input of the run. After 692 more frames, the vault timer hits its target on **frame 17,688** (ending player control and stopping the human speedrun clock), and the **Good Ending** sequence begins 33 frames later at **frame 17,721**. The ending itself requires three single-frame A presses on their earliest legal polling frames: **frame 18,492** to advance past the Congratulations screen to the Score screen, **frame 18,508** to advance from the Score screen to the Ending Epilogue scroll, and **frame 20,114**—the final input of the 20,115-frame movie—to advance from the epilogue into the final credits state at frame 20,176. Omitting any of those three A presses leaves the ending stalled permanently on that screen.

*Finale Whole-Level Comparison*

The Finale (Rooms 31 and 32 through the Good Ending trigger) takes **1,792 frames** (29.818 seconds NTSC) with 8 lag frames in both this TAS and the previous TAS, followed by the exact same ending-screen sequence shifted 73 frames earlier. Because fixed projectile speed, a 254-frame death animation, a 960-frame vault timer, and fixed ending-screen timers gate the finish, tying the Finale confirms neither run lost a single frame at the end.

**Full-Run Summary and Hardware Reliability**

Across the full run, every section either hits the mathematical floor or improves cleanly on the previous TAS: the **Intro** ties at **1,225 frames** (20.383 seconds); **Level 1** finishes in **1,674 versus 1,693 frames** (**-19 frames**, 18 hit points); **Level 2** finishes in **6,994 versus 7,019 frames** (**-25 frames**, -44 cumulative, 14 hit points versus 13); **Level 3** finishes in **6,036 versus 6,065 frames** (**-29 frames**, -73 cumulative, 8 hit points versus 5); and the **Finale** ties at **1,792 frames**, triggering the Good Ending at **frame 17,721** (4 minutes and 54.864 seconds), clocking **4 minutes and 33.932 seconds** under real-time speedrun timing, and finishing the full FM2 movie at **20,115 input frames** (**5 minutes and 34.698 seconds** NTSC, **73 frames** / **1.215 seconds** faster than the previous TAS's 20,188-frame movie).

Every room was audited for unintended waits or errors, proving that each brief pause is strictly necessary. Verified across all 17 Sprite-0 latch timing offsets (-4 through +12) with 17 out of 17 passes, this TAS turns the hidden rules of *Heroes of the Lance* into a clean, durable, frame-tight performance.
