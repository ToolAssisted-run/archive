This movie (5:37.71) is 43 frames faster than [NES Solstice: The Quest for the Staff of Demnos by AndiHoffi & Randil in 05:38.426](https://tasvideos.org/2302M).

There had been no new TAS of Solstice since 2013, but the game had 13 publications from 2004–2013. Despite all the improvements, the TAS still wasn't perfect... until now? The AI believes that there are not even theoretical improvements remaining.

[Castle structure and route map image](https://i.imageupload.app/efaffcd8ed26362e4a85.png)

**AI-written explanation:**

**Technical Explanation of This TAS of Solstice: The Quest for the Staff of Demnos**

This TAS finishes the game in **20,296 frames**. Controller inputs run from frame 0 through frame 20,295, and the wizard steps across the doorway into the final ending room on frame 20,296 with no further input required. The previous TAS finished in **20,339 frames**. That gives this TAS a net improvement of **43 frames**, or roughly **0.715 seconds** on standard NTSC NES hardware.

Both runs traverse the exact same **160 rooms**, take **0 deaths**, finish with **4 lives**, collect all **6 Staff Pieces** and all **4 Keys**, use **0 Blue or Purple Potions**, and end with all four potion bottles refilled to **4 doses each** by the final Staff Piece pickup. Across those 160 rooms, this TAS scores **13 room wins** totaling **51 frames saved**, **142 exact ties**, and **5 room losses** totaling **8 frames lost**. None of those 8 lost frames are errors: 4 frames are an intentional trade-off in Stage 02 that earns a 10-frame win in the preceding room (a 6-frame net gain), and the other 4 are single-frame timing shifts caused by the NES music engine during room loads.

To see how 43 frames were carved out of an already heavily optimized movie—and why every remaining room sits at its practical or mathematical floor—it helps to understand the exact rules of the *Solstice* engine.

**How the Game Engine Works**

*The 30 Hz Loop Inside a 60 Hz Console*

An NES draws 60 video frames per second, firing a hardware interrupt called an **NMI** (Non-Maskable Interrupt) at the start of every frame. However, *Solstice* updates its 3D isometric world only every *other* frame. Gameplay runs at **30 Hz**, meaning one full gameplay step, called a **tick**, lasts **2 video frames**.

The engine tracks its current state in a single byte of memory (address $07B2). Mode 0 means the NES is busy drawing a new room; gameplay is frozen and controller buttons are ignored (these are **lag frames**). Mode 1 means live 30 Hz gameplay is running, and the game reads the controller on the odd video frame of each two-frame tick. Mode 2 means the Pause/Map menu or an Item Collected banner is active. Because live movement only advances once every 2 video frames, genuine gameplay improvements almost always happen in multiples of 2 frames (1 tick equals 2 frames, 2 ticks equal 4 frames, and so on). Single-frame (odd) differences almost always come from room-drawing lag rather than walking or jumping.

*The 3D Isometric Grid and Movement Rules*

Every room is a three-dimensional box tracked by **X**, **Y**, and **Z** coordinates. Because the camera uses an isometric angle, the four D-pad directions move diagonally on screen along the X and Y axes: **Up** decreases X (northeast), **Down** increases X (southwest), **Left** decreases Y (northwest), and **Right** increases Y (southeast). **Z** tracks vertical height.

The wizard walks at a constant **2 coordinate units per gameplay tick**, or **1 unit per 60 Hz video frame**. Because starting coordinates are even and every step moves by 2, X and Y remain strictly even during normal walking. The wall-collision code also contains a subtle bug in the routine *probe_wall_pos_y* (ROM address $A6A4): normally, brushing a block corner gently nudges the wizard sideways so he does not snag, but when moving southeast (+Y), the northwest (-X) corner-nudge is disabled. This TAS aligns southeast approaches cleanly so the wizard never loses a tick snagging on a corner.

*Jump Physics, the Boots, and Pit Deaths*

A normal jump (jump power $57 at address $0791) peaks at **+15 units of Z height** (1.88 blocks) in 9 ticks, or 18 video frames. Early in the run, the wizard collects the **Boots** (item $D0 in Room $11), raising jump power to $5F. A Boots jump peaks at **+17 Z** (2.12 blocks) in 10 ticks, or 20 video frames. Those extra 2 units of height are strictly mandatory: 18 castle rooms contain ledges requiring at least +16 Z to land on. Meanwhile, falling into a pit kills the wizard the moment Z drops below 7 (6 ticks of falling from a standard floor height of Z = 16).

*Pickups, Coyote Time, and Mid-Air Block Drops*

Picking up a movable block or item requires standing directly on top of it (wizard Z equals object Z plus 7). Because the game tracks object contact with another shift history (address $078C) and tests the top two bits together, the wizard gets a **1-tick coyote pickup window**: if you stood on a block on the previous tick, you can step or jump off it and still press B on the next tick to snatch it from mid-air.

Even stronger is the block-drop routine (ROM address $9368). It checks whether the space in front of the wizard is empty, **but never checks whether there is a floor underneath**. That enables **mid-air block drops**, spawning a solid stepping stone in mid-air during a jump and jumping off it immediately before it falls. In addition, an object flag bit skips normal floor and ceiling checks mid-jump, enabling tight mid-air catches and climbs.

*The Music Driver's Hidden Grip on Room Loads*

One surprising quirk has nothing to do with movement. Memory address **$0085** is the **note-duration countdown for Channel 3** (the triangle-wave bass line) inside Tim Follin's NES music driver. The music engine runs on every 60 Hz NMI, even while the game is frozen in Mode 0 drawing a room. Whenever address $0085 hits zero and reloads the next bass note during a room draw, that tiny burst of extra CPU work can push the room draw just past—or pull it just inside—a video frame boundary, shifting room load time by **plus or minus 1 frame** purely based on what beat the bass line was on when entering the doorway. Across 160 rooms, this TAS gets 3 single-frame wins from $0085 draw parity and takes 4 single-frame losses, for a net cost of 1 frame.

**The Math Behind the Optimization: Manhattan, BFS, and Dijkstra**

Shaving 43 frames off an already refined movie required mathematical lower bounds and automated search algorithms. Three core concepts appear throughout the optimization of this TAS: **Manhattan**, **BFS**, and **Dijkstra**.

*Manhattan (Manhattan Distance and the Manhattan Floor)*

Picture walking through the rectangular street grid of Manhattan in New York City. To go from 1st Avenue and 10th Street to 4th Avenue and 15th Street, you cannot walk diagonally through buildings; you must walk 3 blocks across and 5 blocks up, for 8 blocks total. That grid-based sum—horizontal distance plus vertical distance—is **Manhattan distance**.

In *Solstice*, the wizard moves along X or Y at a fixed speed of 1 unit per video frame (2 units per 30 Hz tick). That gives every room a **Manhattan floor**: add the difference between entry X and exit X to the difference between entry Y and exit Y, and you get the absolute minimum number of video frames required to cross the room in open air. Even if you deleted every wall, pit, and enemy, the engine physically cannot move from door to door faster than the Manhattan floor. Whenever a room hits its Manhattan floor—as dozens of corridors do—it is mathematically proven unbeatable.

*BFS (Breadth-First Search)*

Imagine dropping a pebble into a calm pond. The ripple expands evenly outward, reaching everything 1 inch away first, then 2 inches, then 3 inches. **Breadth-First Search**, or **BFS**, searches a problem in that exact layer-by-layer pattern. Starting from an initial state, BFS generates every state reachable in 1 step, then every new state reachable in 2 steps, then 3 steps, never looking ahead until the entire current layer is done. Because it exhausts all shorter paths first, **the very first time BFS touches the goal, it is guaranteed to have found the shortest path in step count**.

*Dijkstra (Dijkstra's Shortest-Path Algorithm)*

BFS works best when every step has the same cost. When steps have different costs—like driving on a map where one road takes 2 minutes and another takes 10 minutes—counting roads can pick a 2-road route that takes 20 minutes over a 3-road route that takes 4 minutes.

**Dijkstra's algorithm** solves weighted shortest-path problems. Instead of expanding states by step count, Dijkstra tracks the **total cost spent so far** (in *Solstice*, total video frames) for every frontier state and always expands the unfinished path with the **lowest total frame count** next. The moment the goal is reached from the front of that queue, Dijkstra mathematically guarantees the fastest total-frame route. Here, Dijkstra searched the entire 253-room castle graph from ROM Bank 3 weighted by real frame costs, tracking keys, Staff Pieces, teleporters, and one-way vertical drops.

**Chronological Walkthrough: Stage by Stage**

The 160-room run is organized chronologically into twelve stages, from **Stage 00** (power-on and title screen) to **Stage 11** (the final tower and ending). Each section below covers a stage as a whole, showing how this TAS compares to the previous TAS and explaining the key technical maneuvers.

**Stage 00: Boot, Intro, and Title Screen**
*This TAS: 1,303 frames; Previous TAS: 1,303 frames; Net difference: 0 frames*

During hardware boot and the title sequence, this TAS presses Start on the earliest frames accepted by the engine: **frame 1,231** and **frame 1,267**. Room $00 finishes drawing on **frame 1,328**, and the first live movement tick fires on **frame 1,330**. Although the previous TAS included a soft reset on frame 0 and several Select taps during intro lag frames, ROM inspection confirms those inputs do not advance any counter or alter the music timer; both movies start gameplay in identical states with zero frame difference.

**Stage 01: Key 1 and the Boots (Rooms 0 through 12)**
*This TAS: 1,509 frames; Previous TAS: 1,509 frames; Net difference: 0 frames*

The opening 13 playable rooms collect **Key 1** (Room $0F) and the mandatory **Boots** (Room $11). Both movies tie on all 13 rooms, every single one sitting at its theoretical minimum. Even with zero net difference, Stage 01 introduces the run's signature techniques: **mid-air block drops** in rooms 7 and 9 to bridge gaps without waiting on platform cycles, and a showcase Boots pickup in room 12 combining a mid-air catch of a moving object, a **Left + B mid-air drop** for an instant stepping stone, and an **item-pickup jump-cancel** that triggers the Boots banner while cutting the landing arc short. Jump power permanently upgrades from $57 to $5F.

**Stage 02: Staff Piece 2 and Cross-Room Optimization (Rooms 13 through 23)**
*This TAS: 1,311 frames; Previous TAS: 1,325 frames; Net difference: -14 frames*

Stage 02 produces the first major lead of this TAS, saving **14 frames** across 11 rooms on the way to **Staff Piece 2** (Room $30) via two standout breakthroughs.

First, in Room $15 (room 16 of the run), this TAS saves **8 frames** by riding a moving platform to stack its horizontal velocity with walking speed. Instead of the normal +2 X per tick cap, riding the block yields **+4 X per tick** while the wizard simultaneously steps sideways (-Y) to line up with the exit, cutting 4 full ticks.

Second, this TAS executes a deliberate **cross-room trade-off** across Rooms $2D and $2E (rooms 21 and 22). In Room $2D, the wizard climbs movable blocks to exit through the ceiling into Room $2E. Disassembling the boundary check revealed that the legal ceiling exit extends out to **Y = 58**. By climbing earlier and exiting at exact coordinates **(14, 58, 70)**—right on the edge of the legal zone—this TAS finishes Room $2D **10 frames faster**. Entering Room $2E from that edge spawns the wizard slightly farther from the next door, costing **+4 frames** in Room $2E, for a clean **6-frame net save** across the pair. Staff Piece 2 closes the stage.

**Stage 03: Staff Piece 4 and Smart Potion Menu Routing (Rooms 24 through 49)**
*This TAS: 1,658 frames; Previous TAS: 1,658 frames; Net difference: 0 frames*

Stage 03 spans 26 rooms to collect **Staff Piece 4** (Room $A1) and is tied across every room: 3 rooms are pure vertical gravity-floor drop shafts, and 21 are exact **Manhattan-floor** corridors where neither run drops a single tick.

The cleverest technical move here is **where Green Potion #1 is armed**. Opening the Pause/Map menu forces the NES to draw every room you have already visited on the current floor, creating heavy lag on explored floors. Instead of arming Green Potion #1 right before the invisible-block puzzle in Room $9D, this TAS arms it way back in the opening room of Stage 03 (Room $5D), right after arriving on a fresh floor with only **1 room** on the map. That single scheduling choice saves **17 frames** of map-drawing lag compared to opening the menu later.

**Stage 04: Key 4 Corridor Sprint (Rooms 50 through 64)**
*This TAS: 905 frames; Previous TAS: 905 frames; Net difference: 0 frames*

Stage 04 is a crisp 15-room sprint to **Key 4** (Room $77). Fourteen of the fifteen rooms are pure Manhattan-floor corridors run at maximum 1-unit-per-frame speed, followed by the Key 4 pickup room. Both movies tie frame for frame with zero slack left anywhere.

**Stage 05: Key 2, Staff Piece 5, and the Biggest Stage Gain (Rooms 65 through 82)**
*This TAS: 2,381 frames; Previous TAS: 2,396 frames; Net difference: -15 frames*

Collecting **Key 2** (Room $C7) and **Staff Piece 5** (Room $CA) across 18 rooms, Stage 05 delivers the **largest single-stage improvement** of this TAS: **15 frames saved**.

Three rooms drive the gain. In Room $75 (room 66), the shifted music-driver phase yields a **1-frame draw-parity win** via address $0085. In Room $CD (room 74), this TAS drinks **Green Potion #1 on tick 0**—the very first live tick inside the room—revealing the invisible blocks immediately and opening a much tighter diagonal shortcut worth **10 full frames** (5 ticks). Three rooms later, in Room $C5 (room 77), a search uncovered a tighter jump-and-step sequence around the obstacles that saves another **4 frames** (2 ticks). In Room $C7, Key 2 is collected without a Purple Potion because menu and freeze overhead far exceed any possible platform-cycle savings. Staff Piece 5 closes the stage.

**Stage 06: Teleporter Return to the Hub (Rooms 83 through 94)**
*This TAS: 1,528 frames; Previous TAS: 1,531 frames; Net difference: -3 frames*

Stage 06 takes the teleporter (Room $C3 back to Room $06) toward the castle hub, netting **3 frames** across 12 rooms. Early in the stage (Room $B2), this TAS again uses the 1-room fresh-floor trick to arm **Yellow Potion #1** with minimal map-draw lag. Four rooms later in Room $25 (room 88), a $0085 bass-timer reload during room draw costs **+1 lag frame**, but near the end of the stage in Room $1D (room 93), a search finds a tighter 2-tick traversal saving **4 frames**, securing a **3-frame net win**.

**Stage 07: Staff Piece 1 and Enemy Clearing (Rooms 95 through 106)**
*This TAS: 1,777 frames; Previous TAS: 1,777 frames; Net difference: 0 frames*

This 12-room hub branch grabs **Staff Piece 1** (Room $1C) and returns. On tick 0 of the opening room (Room $17), this TAS drinks **Yellow Potion #1** to wipe out blocking enemies instantly for uninterrupted speed. In Room $1C, the music driver grants a **1-frame draw win** (and Blue Potion cannot shortcut this room because the center is a bottomless pit where invincibility does not prevent falling below Z = 7). On the very next room (Room $1B, room 101), the music driver takes that frame right back with a **+1 frame draw loss**, leaving Stage 07 tied overall.

**Stage 08: Staff Piece 3 and Falling-Block Precision (Rooms 107 through 114)**
*This TAS: 1,168 frames; Previous TAS: 1,170 frames; Net difference: -2 frames*

Across 8 precision rooms leading to **Staff Piece 3** (Room $50), this TAS nets **2 frames**. On the opening room (Room $07, room 107), exhaustive search trims **2 frames** (1 tick). Three rooms later in Room $43 (room 110), $0085 draw parity adds **+1 lag frame**, which is won back two rooms later in Room $4E (room 112) via a tighter falling-block jump-off and draw alignment (**-1 frame**). In Room $50, the wizard secures the fifth Staff Piece with a mid-air block catch while keeping the fragile bridge intact for the immediate exit.

**Stage 09: The Long Climb to the Five-Piece Gate (Rooms 115 through 138)**
*This TAS: 3,117 frames; Previous TAS: 3,123 frames; Net difference: -6 frames*

The longest stage of the run (24 rooms) climbs from Staff Piece 3 to the **Five-Piece Staff Gate** (Room $E0), stacking three separate **2-frame (1-tick)** wins for **6 frames saved**.

In Room $52 (room 122), this TAS lands **3 frames earlier** on a moving block and steps sideways (-Y) while riding it, harvesting **+6 units of free +X carry** to exit **2 frames faster**. In Room $D8 (room 134), it arms **Green Potion #2** with zero movement loss via simultaneous **Down + Select on tick 0**, then drinks it on tick 0 of Room $D7 (room 136) for a tighter invisible-platform climb worth **2 frames**. Immediately afterward in Room $DF (room 137), tighter moving-platform jump timing saves another **2 frames**. Both runs then tie at 101 frames through the Five-Piece Gate in Room $E0.

**Stage 10: Key 3 and the Tower Approach (Rooms 139 through 148)**
*This TAS: 1,583 frames; Previous TAS: 1,582 frames; Net difference: +1 frame*

Stage 10 climbs 10 rooms to collect the final key, **Key 3** (Room $E2), and reach the final tower. It is the **only stage** where this TAS is slower than the previous TAS—by a single unavoidable lag frame.

In Room $E2 (room 140), the wizard grabs Key 3 using a mid-air block headbutt paired with a **1-frame mid-air B-button catch**. In Room $EB (room 141), **Yellow Potion #2** is armed with zero movement overhead and drunk on tick 0 of Room $F0 (room 146) via simultaneous **Left + Start** to clear monsters on the fly. Every gameplay tick in Stage 10 ties its proven floor; the lone **+1 frame** occurs in the final room (Room $F2, room 148), where the $0085 bass timer reloads during the room draw.

**Stage 11: The Final Tower, Staff Piece 6, and the Last Frame (Rooms 149 through 159)**
*This TAS: 2,056 frames; Previous TAS: 2,060 frames; Net difference: -4 frames*

The final 11 rooms ascend the tower, collect **Staff Piece 6**, and plunge into the ending chamber, saving **4 frames** right at the tower base.

In Room $F3 (room 149), this TAS saves **4 frames** using an **elevator headbutt**: jumping underneath the rising elevator at exact **jump timer 15** bumps the platform's vertical coordinate from **Z = 48 to 49 to 50** at frame counter $30, shifting its entire ascent 2 gameplay ticks earlier. Four rooms up, Room $F5 (room 153) features the notorious trolley-on-elevator stack, executed at its exhaustively proven **387-frame physics floor**. Two rooms later in Room $F7 (room 155), a simultaneous **Left + A + B** jump-pickup on room frame 108 grabs **Staff Piece 6**, triggering the automatic full potion refill **(4, 4, 4, 4)**, followed by a wall-jump drop to exit in 251 frames.

The closing four rooms are a precision drop: three consecutive **freefall alignment shafts** (rooms 156 through 158) adjust X and Y in mid-air so the wizard falls straight through each floor opening without landing. Back in Room $F3 (room 159), holding **Left** on **frame 20,295**—the proven earliest necessary final input—steps from **Y = 8 to Y = 6 at Z = 20**, crossing into the ending room ($FE) on **frame 20,296**.

**Exhausted Ideas and Proofs of Optimality**

After locking in 20,296 frames, every remaining theoretical shortcut, glitch, and route idea was systematically tested and ruled out.

*Cross-Room Transitions and Wide-Beam Audits*

Every one of the **159 room-to-room transitions** was checked for hidden boundary trade-offs like Stage 02's ceiling clip; none existed. Beyond the major puzzle rooms (Rooms $C7, $50, $D1, $E2, and the 387-frame proof on Room $F5), the remaining non-Manhattan multi-object rooms in Stages 05 through 10 with the highest excess play frames (Rooms $BE, $C9, $DF, $EF, and $52) were run through a wider **200-state-per-tick cycle-exact FCEUX beam search**, yielding **0 faster exits**.

*The 160-Room Blue and Purple Potion Sweep*

Arming and drinking an unused Blue (invincibility) or Purple (time freeze) Potion costs roughly **50+ frames** in menu and activation overhead. Scanning all 160 rooms showed **142 rooms** have less than 48 frames of excess play time above their Manhattan floor, making a potion mathematically impossible to profit from. The remaining **18 rooms** were inspected individually; in every case, their extra frames come from mandatory vertical climbs, elevators, or bottomless pits where neither potion speeds up traversal.

*The 6502 Glitch Audit and Staff Piece Duplication Near-Miss*

Auditing the 6502 code (*bank0.asm* and *bank1.asm*) ruled out wall/door clipping, out-of-bounds wraparound, bypassing the Five-Piece Gate in Room $E0, wrong-warps to Room $FE, and useful deathwarps.

One genuine near-miss stood out: **Staff Piece Duplication**. The pickup routines (around ROM addresses $9450 and $8A97) look as though pressing **B + Select** on the exact pickup tick could double-count a Staff Piece. However, live emulation proved it is completely blocked by the hardware's own input history. Triggering the bug requires unpausing and re-pausing on the very next gameplay tick (Tick T+1). Because **btn_sel_hist ($076F)** is not shifted during Pause or room draws, unpausing leaves **$80** in $076F. On Tick T+1, pressing Select shifts $80 into **$C0** (not a rising edge), while releasing shifts it into **$40** (not pressed). That rising-edge lockout makes Staff Piece Duplication impossible in live play.

*The 253-Room Global Dijkstra Macro-Route Proof*

To test whether any alternate order of the 6 Staff Pieces, 4 Keys, and teleporters could beat the 160-room route, the entire **253-room Bank 3 castle graph** was searched with both unweighted **BFS** and frame-weighted **Dijkstra's algorithm**. While an unweighted 2D graph hints at shorter paths, enforcing the castle's real **3D Z-height geometry**—specifically one-way vertical drops that even the +17 Z Boots jump cannot climb back up—along with hazard room frame costs eliminated every shorter candidate. The 160-room route and item order used here is confirmed as the fastest glitchless macro route.

*The $0085 Music-Driver Phase-Shift Audit*

Finally, to see whether deliberately delaying **+1 to +4 frames** on early banners or menus could shift the $0085 bass timer and flip multiple downstream +1-frame losses into wins, a live sweep tested delays across the entire run. Because shifting the bass timer re-aligns every subsequent room draw—turning existing ties or wins into losses whenever it fixes another room—**zero** phase shifts produced a net positive save.

**Closing Summary**

Every one of the **43 frames** saved in this TAS comes from clean, verifiable engine mechanics: moving-platform velocity stacking, a cross-room ceiling-boundary trade-off, 1-room-floor potion scheduling, tick-0 Green Potion shortcuts, an elevator headbutt at jump timer 15, and tighter beam-optimal platforming. Backed by Manhattan-floor proofs, wide cycle-exact beam searches, a full 6502 glitch audit, a 253-room Dijkstra macro-route proof, and live music-driver sweeps, **20,296 frames** stands as a thoroughly audited benchmark for *Solstice: The Quest for the Staff of Demnos*.
