Surprisingly, no TAS of Renegade has been published previously. TASVideos rejected two submissions for being too slow.

This TAS uses the (U) version, which has longer intermission cutscenes than the (J) version used in the [current RTA speedrun record (3:37)](https://www.youtube.com/watch?v=2DAFKcu5oxA). While this TAS is faster overall regardless, examining only the active gameplay time provides the most accurate comparison. This movie is 35.34 seconds (2124 frames) faster than the RTA record in active gameplay.

**AI-written explanation:**

This TAS plays the US release of *Renegade* on Easy Mode from power-on to the ending screen. From the first playable frame of Stage 1 to the moment the ending triggers (RTA timing), this TAS takes **11,660 frames** (3 minutes and 14.01 seconds). That beats the RTA record of 3 minutes and 37.93 seconds (about 13,097 frames) by **23.92 seconds** (1,437 frames). That margin is even larger when accounting for a version difference: the RTA record was played on the Japanese version (*Nekketsu Kouha Kunio-kun*), whose unskippable cutscenes between stages are shorter than the US version by **11.43 seconds** (687 frames) in total. Looking purely at the 15 gameplay rooms where the player has control, this TAS finishes in **9,099 frames** (151.40 seconds) versus about 11,223 frames (186.74 seconds) for the RTA record—saving **35.34 seconds** (2,124 frames) of active gameplay. This TAS finishes with a perfect 40 out of 40 health and stops pressing buttons completely on **frame 11,860** (3 minutes and 17.34 seconds from power-on), letting the game coast untouched for 38 frames straight into the ending at **frame 11,898**.

Before going through the movie chronologically, it helps to understand six core technical rules that drive almost everything you see on screen.

**The Six Engine Rules Behind This TAS**

First is **the Mounted-Kill Death-Blink Halving exploit**, the biggest time saver in the game. When a normal enemy is knocked out by a standing strike or a Running Dash Punch, they fall down and blink out for **64 frames** (over a second) before freeing their slot for a reinforcement or room clear. If the player sits on a downed enemy and finishes them with a **Mounted Punch**, however, the game's code sets their animation timer partway through the death sequence instead of at the start. That cuts the blinking time in half, down to **32 or 33 frames**. Saving half a second on every enemy adds up to tens of seconds across the run, so this TAS almost never finishes an enemy with a normal strike unless that slower death blink can safely run in the background while the player fights someone else.

Second is **the 13-frame Mounted Punch rhythm and the landing-frame trap**. Once mounted, each punch deals 2 damage and can be chained on an exact **13-frame beat** (pressing the attack button on frame 5 after mounting, then every 13 frames). Mashing on alternating frames misses the window by one frame on every punch, losing 2 to 4 frames per enemy. There is also a sneaky one-frame trap: when an enemy hits the ground, they spend one frame in a "landing" state before switching to their true "downed" state. Mounting on that early landing frame accidentally clears the enemy's vulnerability flag, causing every mounted punch to whiff for zero damage. This TAS always waits for the exact true downed frame so every punch connects.

Third is **30 Hz enemy timers and multi-hit stacking**. Although the NES runs at roughly 60.0988 frames per second, *Renegade* only updates most enemy state timers on every *other* frame—30 ticks per second. A downed enemy stays on the floor for 24 ticks (48 real frames), while a two-punch mounted kill takes only 25 to 26 frames. Meanwhile, the hit-detection loop tests every active enemy against the player's hitbox on the same frame. As long as two or three enemies share nearly the same vertical depth (within 3 pixels), a single **Running Dash Punch** (4 damage plus instant knockdown) flattens all of them at once. That leaves enough time to mount-kill one enemy, hop off, and mount-kill the second before they stand up—and by staggering one knockdown slightly ahead of a double knockdown, this TAS even pulls off a **Sequential Triple-Mount**.

Fourth is **deterministic spawn control and RNG manipulation**. In the four scrolling street rooms that open each stage, the game does not pick reinforcement sides randomly. On the exact frame a defeated enemy finishes blinking out, it checks whether the player is left or right of an invisible horizontal midpoint line. Standing on one side forces the next enemy to spawn on the right; standing on the other forces them onto the left. In enclosed rooms and biker rooms, the game instead checks a 16-bit pseudo-random number generator (PRNG) that advances only on specific events—like an enemy spawn, an AI decision, or a Standing Jump Kick. Because that generator is completely deterministic, this TAS nudges its timing or throws a well-placed kick to control spawns, sometimes setting up the random seed *one or two rooms in advance*.

Fifth is **movement physics and boss grapple thresholds**. Triggering a sprint requires a clean three-frame double-tap (*Direction, Neutral, Direction*); pressing Up or Down during those three frames cancels the sprint into a slow walk, and once sprinting, vertical steering is ignored. This TAS therefore lines up vertically while walking diagonally, then fires a pure horizontal sprint. For bosses—who all have 32 health on Easy Mode—the game enforces strict grapple caps: any boss with 16 or more health breaks out of a collar grab, and any boss with 10 or more health throws the player off a mount for zero damage. That is why every boss fight in this TAS (except Stage 1's Jack, who goes into a pit) follows the same mathematical arc: chip the boss down to **8 health** with repeating 6-damage knockdown loops, then mount them at 8 health for four mounted punches and the halved 32-frame death blink.

Sixth is **lag management and hardware verification**. The NES has a fixed CPU budget per frame (about 29,780 CPU cycles) to update physics, check collisions, and prepare graphics before the screen draws the next picture. If too many sprites overlap or too many hit checks fire at once, the CPU falls behind and drops a **lag frame**, freezing inputs for 1/60th of a second. Throughout this TAS, tiny one-pixel vertical shifts are used purely to spread out CPU work and eliminate lag.


**Boot and Title Screen (Frames 0 to 238)**

After power-on, the first 18 frames (frames 0 through 17) are hardware initialization lag frames where the controller is not read. On **frame 18**, the very first frame the game polls the controller, this TAS presses **Select**. The intro code checks for Select and immediately jumps to the title screen initialization routine, skipping over five seconds (more than 300 frames) of intro animation.

Frames 19 through 30 are title-screen loading lag frames. On **frame 31**, the first active title frame, this TAS presses **Start**. Because 1-Player and Easy Mode are already the defaults, no menu navigation is required. Gameplay begins on **frame 238**.


**Stage 1: The Subway (Frames 238 to 1,637)**

Taken as a whole, Stage 1 is a showcase of spawn manipulation and boss physics. This TAS clears all three rooms of Stage 1 in **1,399 frames** (23.28 seconds), compared to 30.18 seconds (about 1,814 frames) in the RTA record—saving **6.90 seconds** (415 frames) across the stage.

*Room 0: Subway Platform (678 frames)*

The subway platform opens with three 8-health grunts and five reinforcements. Although the right edge has a diagonal drop onto the tracks, knocking a regular grunt off takes over 135 frames to fall and despawn—slower than a 101-frame Dash Punch plus Mounted Kill. This TAS instead exploits the room's horizontal spawn midpoint. Staying on or to the left of that invisible line as each enemy despawns forces all five reinforcements to spawn on the right and sprint straight onto the upper exit-door lane at 1.5 pixels per frame, avoiding slow left-side walk-ins.

In Wave 1, the player lines up two grunts on the same depth lane, flattens both with a single two-hit Dash Punch, and chains a Double-Mount. In Wave 2, a subtle lane-bridge setup enables a *reversed* Double-Mount, clearing the pair in opposite order to stay on the fast side of the midpoint. Wave 3 culminates in a **Sequential Triple-Mount**: one staggered Dash Punch followed by a simultaneous two-hit Dash Punch lets the player mount-kill all three enemies back to back. Because the final mount finishes directly beneath the subway car door's trigger box, the player steps inside on the exact first frame the door unlocks (22 frames after the eighth enemy's halved 33-frame blink) with zero extra walking, then rides the 43-frame transition into the train.

*Room 1: Subway Car Interior (478 frames)*

Inside the subway car, six 8-health grunts (three initial and three reinforcements) fight in an enclosed space with no ledges. Here, the random number generator picks each reinforcement's spawn side: even spawns right, odd spawns left. Reinforcements walk in slowly from offscreen and are invulnerable until crossing a boundary, but a sliding Dash Punch extends the player's reach far enough to hit right-spawning enemies *while they are still offscreen*, just 25 frames after spawn.

Through frame-exact timing, this TAS manipulates all three reinforcements onto the right side. Mid-room, it also overlaps a **zero-cost background Dash Punch kill**: knocking out a non-final enemy with a Dash Punch lets its 64-frame death blink tick away in the background while the player is already fighting the final pair. A sliding two-hit Dash Punch then flattens enemies five and six together—catching the sixth right at the offscreen edge—followed by a Double-Mount and a one-frame entry into the right-hand door.

*Room 2: Jack, the Stage 1 Boss (243 frames)*

Jack is a 32-health boss fighting near a diagonal track drop on the right. Instead of fighting four full knockdown cycles, this TAS finishes him in **4.04 seconds** using AI luring and a hidden knockback quirk.

Sprinting right on entry triggers Jack's own 1.5-pixel-per-frame sprint on frame 15, the earliest frame possible. Holding position slightly higher on the platform tricks Jack's AI into skipping his frame-48 Dash Punch. He runs into his fixed sprint cap on frame 56, enters a 15-frame invulnerable braking deceleration, and becomes vulnerable again on **frame 71**.

In *Renegade*'s engine, knockback direction depends on which way the *enemy* is facing, not which way the player strikes. Because Jack faces right, hitting him from his right side with a *leftward* Dash Punch launches him **rightward** toward the tracks while the player slides safely left. Better yet, the boss knockback table applies a huge velocity boost, sending Jack flying **29 pixels** straight over the diagonal ledge. He hits the track pit fall state on frame 106, triggering an unalterable 137-frame sequence (50 frames falling, 64 blinking, 22 clearing the room, and 1 clearing the stage). An unskippable **855-frame** (14.23-second) US intermission follows—nearly four seconds longer than the Japanese version used by the RTA record.

**Stage 2: The Pier and Motorcycle Chase (Frames 2,492 to 5,308)**

Stage 2 is the longest and most technically intricate stage in this TAS, linking all four rooms through cross-room random number manipulation. Taken as a whole, this TAS completes Stage 2 in **2,816 frames** (46.86 seconds), compared to 54.21 seconds (about 3,258 frames) in the RTA record—saving **7.35 seconds** (442 frames).

*Room 0: Pier Grunts (851 frames)*

The pier features three initial 8-health grunts and seven reinforcements, auto-clearing 18 frames after the tenth enemy finishes blinking. The water pit sits on the *left* edge and slants diagonally inward near the top of the pier, bringing the water 35 pixels closer on the upper lane. In Wave 3, this TAS lures two left-spawning grunts upward and knocks *both* into the water from full health with a single leftward Dash Punch; because drowning despawns in 53 frames, that double pit-kill saves 23 frames over a normal Double-Mount.

The hidden masterpiece of Room 0 happens in Wave 4. Delaying a single sprint brake by **one frame** on frame 691 still lands the exact same double knockdown (frame 749) and mount (frame 750), costing **zero frames** in Room 0. Yet that one-frame shift causes an enemy's AI to advance the random number generator four extra times, exiting Room 0 on a "Dream Seed" tailored for Room 1.

*Room 1: Pier Bikers (833 frames)*

Room 1 sends five one-hit-KO motorcycle riders one at a time, each followed by a fixed 124-frame despawn timer (108 frames on Biker 5). A left-riding biker takes 44 frames to reach hitting range, whereas a right-riding biker can be knocked off in just **24 frames** with a diagonal walk and Standing Jump Kick.

Thanks to Room 0's zero-cost Dream Seed, Biker 1 spawns right-riding and drops on frame 24—an instant **20-frame gain**. That Standing Jump Kick also steps the random number generator into a streak where Bikers 2, 3, and 4 all drop on the exact **12-frame spawn floor** with no wasted manipulation, and Biker 5 spawns right-riding too.

On Biker 5, this TAS executes the **Full-Speed Bike Slingshot and Instant Right-Wall Mount**. An early Standing Jump Kick triggers Biker 5's dodge AI, swerving him down to the bottom lane. Hitting him at peak speed right before his motorcycle brakes sends the empty bike coasting **16 pixels further right** than normal. When the room clears and the player enters the scripted mounting sequence, getting within 15 pixels horizontally snaps the player onto the bike relative to the *player's* coordinates rather than the bike's. By standing flush against the right wall of the pier, the player teleports onto the bike as far right as possible, saving frames on the ride offscreen. Just as importantly, that early Standing Jump Kick on frame 563 was timed specifically to set up the random seed *two rooms ahead* for Stage 2's boss.

*Room 2: The Motorcycle Chase (713 frames)*

On the highway, the player must knock out seven bikers to trigger the victory auto-drive. Holding Right caps road speed, locking incoming bikers to their fastest approach of 2.25 pixels per frame. (A hidden Nitro turbo boost exists in the code, but it cannot spawn until roughly 1,302 frames—far longer than this room takes.)

Instead of trading kicks, this TAS abuses the **Body-Bump Teleport Glitch** on all seven bikers. Colliding side-by-side deals zero damage and puts both bikes into a brief stagger. The highway code normally clamps enemy bikers to the right edge of the playable road unless they are still in their "entering" state. The moment a body bump switches an incoming biker from "entering" to "staggered," that clamp fires—**instantaneously teleporting the biker 42 pixels leftward in a single frame** straight into kick range. Simultaneously, the bounce nudges the player past the right boundary, triggering a recovery routine that cancels the player's own stagger in **4 frames instead of 5**. The player lands an immediate one-hit kick knockout, rides out the fixed 36-frame death animation, and repeats the teleport on all seven bikers.

During Biker 7's death animation, this TAS aligns vertically with the victory auto-drive lane to eliminate steering delay and hit the exact 75-frame exit floor. Notably, Room 2 could actually finish in 710 frames with a different seed from Room 1, but this TAS deliberately trades **+3 frames** here so that Room 3 enters on the exact seed needed to save **8 frames** on Joel—a net 5-frame cross-room gain.

*Room 3: Joel, the Stage 2 Boss (419 frames)*

Joel's arena has no pit or ledge, so all 32 health must be removed through combat. Because of the cross-room seed carried from Room 1 through Room 2, Joel skips his usual frame-22 attack and walks straight down into a **Meaty Running Back Kick** and Dash Punch, landing Knockdown 1 on **frame 54** (8 frames faster than normal).

From there, this TAS runs the true speed limit for 6-damage boss loops: **+84 frames per cycle** (14 frames per damage). Because the player's 26-frame Running Back Kick recovers one frame before its 2 damage registers, this TAS begins the Dash Punch sprint input on the *exact frame the Back Kick hits*, landing the 4-damage Dash Punch just **10 frames later**. Spacing is razor-thin: closing within 14 pixels of dizzy Joel on frame 5 of the Dash Punch accidentally body-bumps him into a zero-damage knockdown, so this TAS maintains a 31-to-33-pixel gap.

Because knocking Joel down with a *rightward* Dash Punch makes him stand up 8 frames faster than a leftward one, this TAS sprints back to his left after every cycle (avoiding pressing Down near him above 9 health, which triggers a 60-frame throw-off mount). Four 6-damage cycles drop Joel to **8 health** on frame 306, setting up a frame-334 mount, four 13-frame Mounted Punches (finishing on frame 385), and the halved 33-frame death blink to clear Stage 2 on frame 419. An unskippable **853-frame** (14.19-second) US intermission follows.


**Stage 3: The Alley (Frames 6,161 to 7,642)**

Taken as a whole, Stage 3 clears in **1,481 frames** (24.64 seconds), compared to 33.00 seconds (about 1,983 frames) in the RTA record—saving **8.36 seconds** (502 frames).

*Room 0: Alley Grunts (1,036 frames)*

Room 0 throws three initial grunts and nine reinforcements at the player, and here this TAS cashes in on the **Reinforcement HP Bug**. Stage 3 and Stage 4 grunts are supposed to have 12 health on Easy Mode, and the initial three enemies do. However, the reinforcement spawning routine forgets to add the stage-number offset when looking up enemy health, so **every reinforcement in Stages 3 and 4 only spawns with 8 health**. Only the first three grunts need four mounted punches; all nine reinforcements die in two.

At the end of the alley, Door 0 leads to an optional eight-grunt room (76 total health plus slow walk-ins), while **Door 1** leads straight to Kim (32 health, zero reinforcements). This TAS takes Door 1 to skip the entire eight-grunt room.

Inside the alley brawl, three refinements drive the time down. First, eliminating vertical zig-zagging during mount approaches saves frames on every kill. Second, a deliberate vertical shift after Kill 5 acts as a **lag-buster**, spreading out sprite and collision checks to cut mid-room lag from eight frames down to three. Third, holding Up-Right for 10 frames right after Kill 10 (frame 822) lures the final two enemies 6 pixels closer to Door 1 so Kills 11 and 12 chain with **zero walking frames** between mounts. After Kill 12 on frame 936, the player sprints past Door 0 (staying low to avoid entering it) and walks diagonally into Door 1 on frame 995.

*Room 1: Kim, the Stage 3 Boss (445 frames)*

Kim fights in an enclosed 1-on-1 arena with 32 health and a dangerous quirk: while dizzy from a Back Kick, she projects an invisible **19-pixel contact counter-hitbox** that deals 1 damage and knockback if the player steps too close. Since the player's Back Kick reaches 28 pixels, this TAS spaces every Running Back Kick at least 20 pixels away to whiff her counter completely.

Like Joel, Kim stands up **10 frames faster** from a rightward Dash Punch than a leftward one. After an opening leftward knockdown on frame 50, this TAS flips to her left and executes three consecutive **+84-frame Meaty Running Back Kick + Dash Punch** cycles (frames 142, 226, and 310) to drop her to 8 health. On Cycle 4, shifting two pixels further left before punching recovers the player closer to where Kim lands, saving a sprint frame on the mount approach *and* hitting the **fast 30 Hz death-blink parity** to save an extra frame on her death animation. Four Mounted Punches finish Kim on frame 390, followed by the 32-frame halved blink and 23-frame stage clear, then another unskippable **853-frame** (14.19-second) US intermission.

**Stage 4: The Warehouse Maze and Sabu (Frames 8,495 to 11,898)**

Stage 4 combines an outdoor warehouse brawl, a 16-room labyrinth full of decoy doors that warp players backward into earlier stages, and the final boss fight against Mr. Big (Sabu). Taken as a whole, this TAS completes Stage 4 in **3,403 frames** (56.62 seconds), compared to 69.35 seconds (about 4,168 frames) in the RTA record—saving **12.73 seconds** (765 frames).

Solving the game's extracted door table proves that the shortest possible route through the maze requires exactly five door transitions: **Room 0 → Room 2 → Room 3 → Room 6 → Room 10 → Room 16 (Sabu)**.

*Room 0: Warehouse Exterior (1,095 frames)*

Like Stage 3's alley, the warehouse exterior has three initial 12-health grunts and nine 8-health reinforcements (via the Reinforcement HP Bug) controlled by a horizontal spawn midpoint. A brief opening wait and leftward Dash Punch keep Kill 5 on the optimal side of the midpoint, forcing Reinforcements 3 and 4 to spawn together on the right rather than ping-ponging across the screen. That feeds three rapid Double-Mounts, aided by a one-pixel vertical lag-buster after Kill 7 that removes two lag frames. At the finish, this TAS avoids Dash Punch knockouts on Kills 11 and 12 (preventing a 66-to-74-frame clear penalty), finishing Kill 12 on frame 988 with fast 30 Hz blink parity and entering Door 1 on the exact clear-plus-one frame with zero extra walking.

*Room 2: Maze Room 1 (423 frames)*

This single-screen room holds just three grunts (two 12-health, one 8-health) with zero gameplay lag. Here, the **13-frame Mounted Punch rhythm** shines brightest: across two 4-punch mounts and one 2-punch mount, hitting the exact 13-frame beat instead of alternating-frame mashing saves **10 full frames** in a seven-second room. A rightward Dash Punch on the second grunt saves another 8 frames via faster knockdown, and a smooth diagonal walk reaches Door 0 well before the 55-frame clear timer expires, stepping through on clear-plus-one.

*Room 3: Maze Room 2 — Double Jacks (589 frames)*

Maze Room 2 pits the player against *two* 32-health Jacks at once with no ledges. This TAS treats them as a single boss by **stacking both Jacks on the same vertical lane** so every Running Back Kick and Dash Punch hits both simultaneously—dealing **12 total damage per cycle**. An aggressive opening lands the first double Dash Punch on frame 46 (four frames ahead of a standard setup), propagating through five stacked knockdowns (frames 46, 140, 226, 320, and 406) until both sit at **4 health** side by side. Because a 2-punch mounted kill takes 26 frames inside Jack's 30-frame downed window, the player sprints in, brakes cleanly, mounts Jack 1 on frame 433, finishes him on frame 458, dismounts on frame 460, and executes an **instant zero-walking-frame Mount 2 on frame 461** to finish Jack 2 on frame 486, exiting Door 0 on clear-plus-one with zero lag.

*Room 6: Maze Room 3 — Two Bikers (366 frames)*

Maze Room 3 features two one-hit-KO bikers and a three-door exit where Door 2 warps back to Stage 3. Every gate hits its exact engine floor: Biker 1 rides across the lower arena and enters an invulnerable brake and U-turn from frames 37 through 49, so a 38-frame diagonal walk and Standing Jump Kick knocks him out on **frame 50**, the first legal frame. The reinforcement spawns 124 frames later (frame 174), drops on the exact 12-frame spawn floor (frame 186), and clears the room 132 frames later (frame 318). Standing flush against the top wall inside Door 1's trigger box **automatically enters the door on clear-plus-one with zero buttons pressed**, avoiding the one-frame penalty of pressing Up on the clear frame.

*Room 10: Maze Room 4 — Three Bikers (498 frames)*

Maze Room 4 mirrors Room 6 with three bikers, hitting the exact floor on each: Biker 1 on frame 50, Biker 2 on frame 186 (+12 frames after spawn), and Biker 3 on frame 322 (+12 frames after spawn). Biker 3 catches the fast 30 Hz blink parity (clearing in 131 frames), and top-wall pre-positioning auto-enters Door 1 on frame 454 with zero inputs, loading the final boss room on **frame 11,466** with a clean random seed where Sabu walks straight down instead of opening with gunfire.

*Room 16: Mr. Big / Sabu, the Final Boss (432 frames to Ending; 394 frames of Input)*

On Easy Mode, Sabu fights alone with 32 health and a pistol. Because a non-knockdown hit at 1 health cannot kill him, mounting him at 8 health for the halved 32-frame death blink saves **64 frames** over a Dash Punch knockout (which takes 96 frames to trigger the ending).

Sabu's main obstacle is his facing AI. After a fast rightward Dash Punch knockdown (70 frames to stand up versus 78 for a leftward knockdown), Sabu wakes up facing right. If the player waits to his left on the same vertical lane, he shoots without turning around. This TAS solves that with the **Y-Offset Turn-Lure**: stepping at least 4 pixels off Sabu's vertical lane while to his left on Cycles 3 and 4 forces him to turn left two frames after waking up and walk instead of shooting.

That turn-lure unlocks **three consecutive +86-frame fast-knockdown cycles**—the exact floor of 4 wakeup invulnerability frames, 12 frames from Running Back Kick to Dash Punch, and 70 frames of fast knockdown. Cycle 1 lands a leftward Dash Punch on frame 56 (waking on frame 134), Cycle 2 lands a rightward Dash Punch on frame 150 (waking on frame 220), Cycle 3 uses a 6-frame upward Y-lure for a rightward Dash Punch on frame 236 (waking on frame 306, saving 10 frames), and Cycle 4 uses a 3-frame downward Y-lure plus a maximum-range 36-pixel Running Back Kick on frame 310 to land the final rightward Dash Punch on frame 322, leaving Sabu at **8 health**.

Sabu hits his mountable downed state on frame 346. After a sprint-brake approach, the player mounts on **frame 349** and fires four Mounted Punches on the exact 13-frame rhythm—inputting them on frames 355, 368, 381, and **394**. That fourth punch on relative frame 394 (**absolute frame 11,860**, pressing B alone) is the **exact final input of this TAS**. The movie file ends right there with zero trailing blank frames. Feeding zero inputs thereafter automatically lands the fourth punch on frame 400 (absolute frame 11,866) to knock Sabu out, plays the halved 32-frame death blink, and reaches the Ending on relative **frame 432** (**absolute frame 11,898**). Dropping that single final button press leaves Sabu alive at 2 health and never reaches the ending, proving frame 11,860 is the exact last necessary input.

**Final Summary**

From power-on to the last necessary button press, this TAS runs **11,860 input frames** (3 minutes and 17.34 seconds), coasting untouched to the ending 38 frames later at **frame 11,898** (3 minutes and 14.01 seconds from Stage 1 start). Across the four stages, it beats the RTA record by **6.90 seconds** in Stage 1, **7.35 seconds** in Stage 2, **8.36 seconds** in Stage 3, and **12.73 seconds** in Stage 4—saving **35.34 seconds** of active gameplay and **23.92 seconds** overall despite 11.43 seconds of longer US intermissions.
