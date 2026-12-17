This movie (7:38.48) is **160 frames** faster than [my previous Super Mario Bros. 2 TAS](https://toolassisted.run/runs/M100142/) (7:41:14) and 161 frames faster than the original movie [NES Super Mario Bros. 2 "warps" by Aglar & andrewg in 07:41.157](https://tasvideos.org/1724M).

154 frames saved are the net result of the fast rocket glitch, and 6 frames saved are the net result of independent optimizations.

I am giving co-author credits to Aglar and AndrewG for the baseline comparison movie and Maru for World 4-1 optimization.

**AI-written explanation:**

This TAS completes *Super Mario Bros. 2* (NTSC, USA PRG 0) in **27,554 frames**, or **7 minutes and 38.478 seconds** at the NES's exact NTSC rate of 60.0988 frames per second. Compared to the previous TAS, which finished in **27,714 frames** (7 minutes and 41.141 seconds), this TAS saves **160 frames**, or **2.662 seconds**. Most of that time comes from two spectacular new uses of the **Fast Rocket Glitch** in World 4-1 and World 7-1, backed up by tighter movement, smarter enemy manipulation, lower lag, and two "time-travel" memory tricks where a zero-cost adjustment in one world leaves behind a byte of memory that saves a frame thousands of frames later. Along the way, this TAS also trims total lag from **559 unpolled / 487 NMI** frames down to **558 unpolled / 484 NMI** (with zero gameplay lag outside one unavoidable six-frame corridor in World 1-2).

Before walking through the movie chronologically from boot to the final door, four invisible systems inside the NES explain almost everything you see on screen.

**Four Invisible Mechanics Behind Everything You See**

**1. Subpixels.** On screen, characters move in whole pixels. Inside the NES's memory, each pixel is split into **16 subpixels**. Toad's normal top running speed is **36 subpixels per frame** (2.25 pixels per frame), while his top speed while carrying an enemy or vegetable is **43 subpixels per frame** (about 2.69 pixels per frame). Because subpixels carry over through doors and room transitions, finishing one room with 15 subpixels instead of 0 can put Toad or Luigi a full pixel ahead in the next room—sometimes turning a narrow miss into a 1-frame save.

**2. Carry speed and "hands-free" desyncs.** Toad is the fastest runner in the game, and he runs *faster* while holding an object over his head (43 subpixels per frame) than with empty hands (36). Normally, picking up an item locks you into a slow lifting animation. Throughout this TAS, Toad sidesteps that penalty either by grabbing enemies in midair with zero slowdown, or by triggering a **carry-speed desync**—plucking a POW block or large vegetable on an exact frame while moving so the game grants full carry speed without the normal pickup slowdown.

**3. Simultaneous Opposite Cardinal Directional (SOCD) inputs and zipping.** A real NES D-pad has a plastic pivot that stops you from pressing Up and Down—or Left and Right—together. In a TAS, software can send both directions on the same frame. Because the programmers never expected both buttons at once, the movement code breaks in useful ways. On vines and ladders, holding Up and Down causes the game to read an out-of-bounds speed value, launching the player upward at blistering speed (a **vine zip** or **ladder zip**). On the ground, a single frame of Left+Right can occasionally trigger a math wraparound that grants instant maximum forward speed.

**4. Lag frames and the global timer.** The NES CPU has just under 1/60th of a second to finish all game logic before the screen draws the next frame. If too many enemies, bullets, or scrolling tiles are active at once, the CPU misses its deadline and the game freezes for a frame (a **lag frame**). Separately, the game maintains a **global frame counter** that ticks up every active frame and resets to a fixed value on every character select screen. Bosses like Birdo and Wart check this global counter to decide when to shoot eggs or spit vegetables, meaning a 1-frame save early in a stage can occasionally shift a boss's cycle later in that same stage.

**Boot and World 1-1**

*Level Total:* **2,960 frames** (49.252s) vs. **2,964 frames** (49.319s) in the previous TAS — **4 frames faster**. Boot takes 9 frames in both runs. *Character:* Toad. *Lag:* 93 unpolled / 84 NMI vs. 95 / 86 (2 lag frames eliminated).

After 9 frames of boot and character select, World 1-1 opens with Toad dropping down the waterfall cave and bursting into the overworld, immediately grabbing a Shyguy in stride to hit his 43-subpixel-per-frame carry speed.

The first timesave happens at the first Subspace door in Area 2. Instead of waiting on the ground to throw the Magic Potion, this TAS executes an **airborne neutral-B leftward throw**, releasing the potion in midair so the Subspace door opens **1 frame earlier**. Inside Subspace, the room is locked to 71 frames, and Toad exits with optimal horizontal subpixels and forward momentum.

The second half of Area 2 delivers **2 more frames saved** by eliminating gameplay lag completely. As Toad sprints across the hills, he triggers a **POW Carry Desync**—grabbing a POW block in a way that grants carry-speed physics while keeping his movement fluid. In the previous TAS, the mix of active enemies and rapid scrolling pushed the NES CPU over its cycle budget twice, causing 2 lag frames. By tuning Toad's jump arcs and enemy despawn timing, this TAS keeps the CPU under budget for **0 gameplay lag frames**, saving 2 full frames and setting up an ideal entry into Area 3.

Area 3 breaks World 1-1 wide open. Normally, players climb the cave, cross an extra bridge screen (Area 4), and drop into Pink Birdo's room (Area 5). Instead, this TAS chains two classic glitches: the **Downward Vine Clip** and **Item Smuggling**. Near the top of the cave, Toad plucks two bombs—the first 2 frames earlier and the second 1 frame earlier than in the previous TAS—to blast a small pocket beside a vine. By pre-holding the jump button to bypass a rising-edge input check, Toad grabs the vine **1 frame earlier** and clips straight *down* through the solid floor. Because the vertical cave connects downward to the boss room's memory boundary, falling through the bottom warps Toad straight into Area 5, skipping Area 4 completely. Better yet, Toad grabs a Pink Shyguy right as he transitions, keeping the game's "held object" slot populated across the room swap and **smuggling the Shyguy** directly into Pink Birdo's room for an immediate first hit.

In Pink Birdo's room, this TAS uses just 1 mandatory frame of Up+Down+Left+Right to zip up the opening vine and launches an early descending throw from the roof edge. Because Birdo has a strict **33-frame invulnerability window** after every hit, the three hits land on the exact mathematical minimum spacing. Toad grabs the Crystal Orb on the frame of the third hit, waits out the Hawkmouth, and exits damageless. After the fixed 172-frame No Bonus screen, World 1-1 finishes **4 frames ahead** of the previous TAS.

**World 1-2**

*Level Total:* **1,824 frames** (30.350s) vs. **1,824 frames** (30.350s) in the previous TAS — **tied**. *Character:* Toad. *Lag:* 40 unpolled / 33 NMI vs. 40 / 33.

World 1-2 starts with a single-frame A press to keep Toad, resetting the global frame timer. Toad immediately performs the **Double-Carpet Ride**: Pidgit's flying carpet moves at **64 subpixels per frame** (4 pixels per frame), nearly twice Toad's unassisted running speed. Toad knocks the first Pidgit off its carpet, rides it rightward, and hops seamlessly onto a second carpet to fly across the gap to Page 6.

This stretch contains the **only unavoidable gameplay lag in the entire movie**: 6 lag frames as the NES scrolls at 4 pixels per frame through a dense section of enemies and tiles. Testing confirmed that even muting the background music would not remove any of those 6 frames without slowing down the carpet itself. At the end of the ride, Toad crouch-throws a Magic Potion to open the Page 6 Subspace door, aligning his subpixels so the exit wraps him to the hardware-maximum starting position when returning to the overworld.

Emerging from Subspace, Toad triggers a **Large Vegetable Hands-Free Carry Desync**—plucking a large vegetable on the exact frame that locks in an 8-frame pickup freeze followed by a 43-subpixel-per-frame sprint to the boss door, plus a 15-frame ledge jump that upgrades his vertical subpixels so he lands on the boss room floor 1 frame earlier. Inside Pink Birdo's room, Toad executes another damageless **33-frame flinch-lock triple hit**, tying the previous TAS at 505 frames.

Yet something extraordinary happens during those 505 frames. The NES stores active enemies in an array of memory slots—positions, speeds, and subpixels. When an enemy despawns or a level ends, the game does **not** wipe every byte of those slots back to zero; leftover ("stale") subpixel bytes sit quietly in memory until another enemy spawns in that exact slot later. During World 1-2's Birdo fight, Toad makes a zero-cost 7-frame micro-adjustment to control where an extra egg despawns in enemy slot 5, leaving behind a specific vertical subpixel byte (hex 60 instead of hex C0). That byte rides untouched through World 1-3, the warp to World 4, and the first half of World 4-1—over **3,000 frames later**—where it shifts an enemy's vertical bounce and saves **1 full frame**.

**World 1-3**

*Level Total:* **1,442 frames** (23.994s, including the 162-frame Warp Screen) vs. **1,442 frames** in the previous TAS — **tied**. *Character:* Toad. *Lag:* 20 unpolled / 14 NMI vs. 20 / 14.

World 1-3 is a pure sprint to the first Warp Jar. Keeping Toad, he scoops up a **Pink Snifit** on frame 162 and holds his maximum 43-subpixel-per-frame carry speed for **537 consecutive frames** across the bridge.

Right before plucking the Page 9 Magic Potion, Toad performs a 1-frame hop that arcs the Snifit into a pit so it despawns off the bottom of the screen right before the potion room loads; leaving it alive would overload the CPU and cost up to 6 lag frames. Toad then opens the Subspace door with **0 gameplay lag**.

Inside Subspace stands the jar that warps from World 1 to World 4. This TAS uses a **single-frame Down+B input** right above the jar, latching Toad's crouch flag while bypassing a horizontal speed clamp that normally slows him when B is released. That squeezes out an extra **9 subpixels** of rightward position on the exit frame—giving Toad a 9-subpixel head start when World 4-1 spawns. After the 162-frame warp screen, World 1 finishes in **6,235 frames**, **4 frames ahead** of the previous TAS.

**World 4-1**

*Level Total:* **2,810 frames** (46.756s) vs. **2,881 frames** (47.938s) in the previous TAS — **71 frames faster** (-1.181s). *Character:* Toad. *Lag:* 29 unpolled / 24 NMI vs. 28 / 24 (+1 unpolled pause-load lag frame).

World 4-1 is the first huge turning point of this TAS, jumping the lead from 4 frames to **75 frames** in one stage.

In the previous TAS, Area 0 was an icy sprint carrying a Flurry to the hidden Rocket at the end of the area, followed by a slow ride upward at just 2 subpixels per frame. This TAS breaks that wide open with the **Pause + Player 2 Fast Rocket Glitch**—a trick using Controller 2 (completely legal on real NES hardware).

The programmers put a hidden anti-softlock command in the pause routine: if you pause with Start on Controller 1 and hold **Up+A+B on Controller 2** when you unpause, the game kills your character—setting your health to zero and launching you upward off the screen at **-32 subpixels per frame**. However, if Toad plucks the hidden Rocket, pauses mid-ascent, and hits **Start on Controller 1 and Up+A+B on Controller 2 on the exact same frame**, a conflict happens in memory. The game runs the Controller 2 suicide routine—draining Toad's health to zero and writing that **-32 subpixels per frame** upward velocity—*but* because Toad is inside the Rocket state, the Rocket's code overrides the normal death physics. Toad stays safely inside, and the Rocket inherits the death-launch speed, blasting off the top of the screen **16 times faster than normal**.

Pairing a zero-brake 796-frame carry sprint across the ice (13 minimal jumps and a lossless midair throw) with this Fast Rocket Glitch clears Area 0 in **1,085 frames** instead of 1,188—saving **103 frames (1.714 seconds)** in a single room.

The catch is that arriving in Area 1 with zero health forces Toad through a mandatory **30-frame shrinking animation**, plus 1 extra frame of rocket ascent and 1 frame to unlock control (**+32 unavoidable frames**). From the first frame Toad regains control, however, he zooms: a 6-frame low-gravity jump float lands cleanly on the ice, he scoops up an Autobomb for 351 straight frames at 43 subpixels per frame, swaps to a Flurry mid-sprint, and weaves through 23 minimal jumps. This is also where World 1-2's **stale memory byte** finally cashes in, shifting an enemy's vertical bounce to save **1 full frame**. Active gameplay in Area 1 ties the previous TAS to the exact frame (**928 frames**), grabbing the Crystal Orb cleanly and entering the Hawkmouth (which automatically restores Toad's health and full size). Even after the 32-frame shrink tax, World 4-1 nets **71 frames (1.181 seconds)** saved.

**World 4-2**

*Level Total:* **2,582 frames** (42.963s, including the 162-frame Warp Screen) vs. **2,582 frames** in the previous TAS — **tied**. *Character:* Toad. *Lag:* 43 unpolled / 35 NMI vs. 43 / 35.

World 4-2 highlights two signature movement exploits: **vine zipping** and the **Signed-Overflow Instant Speed Glitch**. On the opening ice ledge, Toad taps Left for 1 frame in midair to align his grab on the vertical vine, then holds Up+Down for 14 frames to zip off the top of the screen into Area 1 (the whale ocean). As he lands, a single frame of Left+Right triggers the **Signed-Overflow Instant Speed Glitch**, wrapping the NES's 8-bit signed velocity math past its negative limit directly to **+36 subpixels per frame** forward and skipping the slippery ice acceleration phase.

Toad then grabs a Beezo and sprints across the spouting whales for **747 unbroken frames at 43 subpixels per frame** with 14 minimal jumps and just 1 SOCD frame. Inside Area 2's ice-pillar cave, Toad threads 16 jumps with **zero SOCD frames** and **zero gameplay lag**, enters the Page 8 Subspace door, and drops into the second **Warp Jar** with a single-frame Down press to leap from World 4 to World 6.

**World 6-1**

*Level Total:* **3,119 frames** (51.898s) vs. **3,120 frames** (51.915s) in the previous TAS — **1 frame faster**. *Character:* Toad. *Lag:* 75 unpolled / 68 NMI vs. 75 / 68.

World 6-1 opens with a 929-frame desert sprint over quicksand and Cobrats (20 minimal jumps, zero lag, zero SOCD). The **1-frame save** happens inside the pyramid (Area 1, Part 1) on the way to the Page 2 Key Jar. Where the previous TAS needed three jumps to climb the stepped interior ledges, this TAS executes a **crouched jump** off the lower ledge to skip the third jump completely, then adds a 1-frame midair jump tap and subpixel alignment to drop into the jar on **frame 261**—a strict lower bound that saves **1 full frame**.

Inside the jar (Area 3), Toad digs through 10 layers of sand, grabs the Key, and climbs out with 6 minimal jumps and zero SOCD. Back in the hallway with Phanto in pursuit, Toad clears the pit with a 21-frame jump tuned for optimal vertical subpixels and unlocks the boss door. In the Green Birdo room, a rapid mushroom-block and egg sequence ties the previous TAS at 508 frames while planting a **second zero-cost stale memory byte** (hex 60) for World 6-2.

**World 6-2**

*Level Total:* **2,444 frames** (40.666s) vs. **2,443 frames** (40.650s) in the previous TAS — **1 frame slower** (*deliberate RNG investment*). *Character:* Luigi. *Lag:* 45 unpolled / 40 NMI vs. 45 / 40.

At World 6-2, this TAS switches from Toad to **Luigi** (2 non-zero inputs: Left, then A). Although Luigi runs and lifts more slowly than Toad, World 6-3 and World 7-1 feature huge vertical climbs and gaps where Luigi's super-high flutter jump saves far more time.

Across the 10-page nighttime Albatross and Beezo sprint, Luigi uses two minimal opening jumps to hit dual hardware-maximum subpixels, briefly turns left for 14 frames in midair to manipulate enemy spawns, trims 26 frames of jump-button holds, and reaches the boss door with zero lag and zero SOCD. Inside the boss room, Luigi deliberately takes a hit from Birdo for a faster kill. Aided by World 6-1's stale memory byte, he matches the previous TAS's 678-frame boss fight—and then **deliberately waits 1 single frame** before walking into the Hawkmouth.

Why give up 1 frame on purpose? Because every active frame ticks the game's pseudo-random number generator (PRNG) forward by one step. World 6-3's character select screen resets the *global frame timer*, **but does not reset the PRNG**. Without that 1-frame wait, Red Birdo in World 6-3 would spit fireballs instead of eggs, costing **32 frames**. Investing **1 single frame** here nudges the PRNG forward by one step without shifting World 6-3's global timer.

**World 6-3**

*Level Total:* **2,314 frames** (38.503s) vs. **2,314 frames** (38.503s) in the previous TAS — **tied**. *Character:* Luigi. *Lag:* 73 unpolled / 66 NMI vs. 73 / 66.

World 6-3 opens with a plunge onto a ladder and a 24-frame Up+Down ladder zip in Area 0. In Area 1, this TAS finds another **1-frame save**: climbing 2 frames higher on the vine before detaching, Luigi launches leftward across the sky and performs a razor-thin **corner graze** with a 5-frame jump hold and a single midair jump tap to reach the hidden shortcut door **1 frame earlier** (326 frames vs. 327), skipping most of the fortress. After a 284-frame leftward cave sprint in Area 4, Luigi faces Red Birdo.

Here, World 6-2's 1-frame PRNG investment pays off: Red Birdo spits **two eggs** instead of fireballs. Luigi lifts a mushroom block, jumps, and throws it so it smashes into Birdo for Hit #1 *and* pops the second egg straight up into the air. While Birdo flashes through her 33-frame invulnerability window, that airborne egg arcs back down and bonks Birdo on the exact first vulnerable frame for an **automatic Hit #2**, followed by Hit #3 directly into the Crystal Orb grab. Because Area 1's 1-frame save shifted the global timer by 1 frame, Birdo's second egg spawns 1 frame later relative to the room start (532 vs. 531), balancing Area 1's -1 frame to a clean tie.

Next is **Triclyde**, the three-headed fire-breathing snake. Using a zero-cost crouch entry from Red Birdo's room to align the spawn timer, Luigi lifts a mushroom block, uses held-B air-braking to preserve an odd horizontal velocity for a pixel-perfect drop, and takes a calculated damage shrink right after Hit #1 to weave beneath Triclyde's fireballs. He lands Hit #2 and Hit #3 on the exact 33-frame minimum, flutters past the ledge, clears a floor block, and stands right where the Crystal Orb drops—tying the previous TAS at **661 frames**.

**World 7-1**

*Level Total:* **2,762 frames** (45.958s) vs. **2,846 frames** (47.355s) in the previous TAS — **84 frames faster** (-1.398s). *Character:* Luigi. *Lag:* 58 unpolled / 50 NMI vs. 57 / 50 (+1 unpolled pause-load lag frame).

World 7-1 is the single biggest time-saving stage in the movie, delivering an **84-frame (1.398-second) net improvement**.

After a clean opening cloud climb and 3-SOCD ladder zip in Area 0, Luigi arrives in Area 1—home to the game's second hidden Rocket. This TAS unleashes the **Pause + Player 2 Fast Rocket Glitch** a second time, paired with a tighter approach: a 2-frame opposite-direction ladder launch, a brief midair speed clamp, and a 77-frame jump that **grazes the tower roof by just 2 subpixels** (one-eighth of a pixel) to pluck the Rocket on the earliest physically possible frame. Mid-ascent, he pauses and unpauses with **Up+A+B on Controller 2** on the exact same frame. Luigi's health drops to zero while the Rocket hijacks the death-launch speed and blasts off 16 times faster than normal, slashing Area 1 from 651 frames down to **531 frames**—a **120-frame (nearly 2-second) save** in a single screen.

Arriving in Area 2 with zero health again triggers a mandatory **30-frame shrinking animation** (+31 frames with ascent/unlock). Once Small Luigi regains control, however, this TAS **beats the previous TAS's active gameplay by 1 full frame** (399 vs. 400). A 2-frame neutral pause mid-climb stops a Gray Snifit from firing its first bullet (preventing gameplay lag and clearing the tower roof), while a 1-frame jump-button shift tunes Luigi's exit vertical subpixels to hex E0.

That hex E0 vertical subpixel pays off immediately in Area 3, the 4-page vertical ladder climb, preventing a subpixel borrow on the first launch for **2 full extra pixels of height**. Luigi zips up five screen-scrolls using **72 SOCD frames**, idling during every scroll freeze, and ties the previous TAS at 538 frames.

Area 4 is the **Green Birdo** boss room, where the Fast Rocket Glitch carries one last small cost. In the previous TAS, Big Luigi took damage mid-fight to walk through Birdo's hitbox and grab the egg faster. Because Small Luigi already has zero health, any hit is fatal. Instead, this TAS executes a slick **damageless** Small Luigi fight: lifting Birdo's first egg 1 frame earlier, air-braking into a second lift 1 frame earlier, parking the egg behind Birdo with a zero-velocity drop-throw, and arcing a minimum-height jump over Birdo's head to land Hit #3 and grab the Crystal Orb in midair. Exhaustive analysis confirmed **546 frames** (+6 vs. the previous TAS) is the exact geometric floor for damageless Small Luigi. Even after paying both the 31-frame shrink tax and the 6-frame damageless Birdo tax, World 7-1 still finishes **84 frames (1.398 seconds) ahead**, pushing the cumulative lead to **159 frames**.

**World 7-2**

*Level Total:* **5,288 frames** (87.988s) vs. **5,289 frames** (88.005s) in the previous TAS — **1 frame faster**. *Character:* Toad. *Lag:* 77 unpolled / 70 NMI vs. 78 / 71 (1 lag frame eliminated).

For the final stage, this TAS switches back from Luigi to **Toad** (2 non-zero inputs: Right, then A), resetting the global frame timer one last time so Toad's speed can shine.

Across the castle exterior conveyor belts (Area 0), the conveyor-and-chain chamber (Area 1), and the sprawling castle interior Key run (Area 2), this TAS matches the previous TAS's room times to the exact frame. Inside Area 2, this TAS also **eliminates 1 frame of load lag** (15 unpolled / 14 NMI lag vs. 16 / 15 in the previous TAS). Crucially, eliminating that lag frame does *not* make Area 2 shorter in real time—both runs finish Area 2 in **1,198 frames** (0 frames difference). Instead, because lag frames freeze the CPU and do not increment the global frame counter, having 1 fewer lag frame inside the same 1,198-frame room causes the global counter to tick **+1 extra time** compared to the previous TAS.

After grabbing the Key from Red Birdo, returning through the castle, and threading a 1-frame crouched jump with a 3-frame button release and 9-frame glide through the Spark and Birdo chamber (Area 4), Toad steps through the boss door to face the **Animated Hawkmouth**—and pulls off the run's final speed breakthrough, **beating the previous TAS by 3 full real frames** (522 frames vs. 525).

First, Toad uses his 43-subpixel-per-frame carry speed to cross the room and wake up the Hawkmouth **3 frames earlier**. Second, he performs a low-gravity walk-off onto a moving mushroom block and executes a **single-throw Wall-Drop Double-Hit**: throwing the block so it strikes the Hawkmouth once, drops straight down off the wall, and hits it a second time automatically 33 frames later. Third, he times the killing third hit to land on an **even global frame**. Because the Animated Hawkmouth's death screen-shake checks whether the global frame counter is even or odd, landing on an even frame makes the shake last **30 frames instead of 31**, locking in the full **3-frame victory** as Toad steps into Wart's throne room.

Inside the throne room, **Wart** can be defeated only by tossing six vegetables from the Dream Machine dispenser into his open mouth. However, the dispenser does not run on its own private room timer; it checks the game's **global frame counter** (which has been ticking continuously since World 7-2's character select screen) and only spits out a vegetable when that counter hits specific values. Here is where the math comes together: entering Wart's room, the global counter has shifted by **+1** from the 1 fewer lag frame in Area 2 and **-3** from saving 3 real frames on the Animated Hawkmouth—a **net shift of -2** on the global clock. Because the global counter arrives 2 ticks earlier, Toad has to wait **2 frames longer** for the dispenser's sixth cycle to line up, making the final room **2,234 frames** vs. **2,232 frames** in the previous TAS (+2 frames). Combined with the 3 real frames saved on Animated Hawkmouth, World 7-2 finishes **1 frame faster overall** (5,288 vs. 5,289), sealing the full-game victory at **160 frames (-2.662 seconds)**.

Because Wart's six vegetable cycles are strictly locked to that global clock, there are long stretches where Toad is simply waiting for the next vegetable to pop out—or waiting for Wart's defeat animation to unlock the final door. Rather than standing still, this TAS turns every spare window into **entertaining viewer playaround**: snappy hops, midair ducks, rhythm-timed dashes, and even plucking and tossing a cheeky **seventh vegetable** after landing the sixth and fatal blow. None of it costs a single frame: the sixth vegetable lands on the earliest possible frame (16 frames after Cycle #6 spawns, on an even global frame for the fastest defeat animation), Toad freezes at full running speed directly on the final door trigger as it unlocks, and the **final input of the entire movie** is a single-frame **Up** press on **frame 27,553** (entering the ending four frames later on frame 27,557).

**Final Level-by-Level Summary**

**Boot and World 1-1:** 2,969 frames vs. 2,973 (**-4f**) — airborne Subspace throw (-1f), zero-lag POW carry sprint (-2f), and pre-held jump 2-bomb downward vine clip (-1f).

**World 1-2:** 1,824 frames vs. 1,824 (**0f**) — Double-Carpet ride, Large Vegetable desync, and planting a zero-cost stale memory byte for World 4-1.

**World 1-3:** 1,442 frames vs. 1,442 (**0f**) — 537-frame Pink Snifit carry sprint, pit despawn lag avoidance, and +9 subpixel Warp Jar setup.

**World 4-1:** 2,810 frames vs. 2,881 (**-71f**) — first Pause + Player 2 Fast Rocket Glitch (-103f in Area 0, +32f forced shrink in Area 1, with World 1-2's stale memory byte helping tie active play).

**World 4-2:** 2,582 frames vs. 2,582 (**0f**) — 14-frame vine zip, Signed-Overflow Instant Speed Glitch, and 747-frame Beezo whale sprint.

**World 6-1:** 3,119 frames vs. 3,120 (**-1f**) — pyramid crouched jump skipping a third jump (-1f) and planting a zero-cost stale memory byte for World 6-2.

**World 6-2:** 2,444 frames vs. 2,443 (**+1f**) — Luigi switch and deliberate 1-frame PRNG concession to unlock World 6-3's Double Egg pattern.

**World 6-3:** 2,314 frames vs. 2,314 (**0f**) — 2-subpixel vine corner graze (-1f) balanced by Red Birdo's global timer (+1f), Double Egg auto-hit, and Triclyde tie.

**World 7-1:** 2,762 frames vs. 2,846 (**-84f**) — second Pause + Player 2 Fast Rocket Glitch (-120f in Area 1, +31f forced shrink offset by -1f independent active play in Area 2, 0f ladder zip tie, and +6f damageless Small Luigi Birdo).

**World 7-2:** 5,288 frames vs. 5,289 (**-1f**) — -3f real-time save on Animated Hawkmouth (Wall-Drop Double-Hit + even-frame screen shake) and 1 fewer load lag frame in Area 2 (0f real-time, +1 on global counter), combining for a -2 global-clock shift that adds +2f on Wart's dispenser (+0 - 3 + 2 = -1f net), finishing on frame 27,553.
