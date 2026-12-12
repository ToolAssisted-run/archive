This movie (5:16.51) is 684 frames (11.38 seconds) faster than [NES Milon's Secret Castle by hisatoki in 05:28.433](https://tasvideos.org/557M), beating a TAS that had not been challenged for over 20 years.

The game is far more difficult to TAS than I imagined. It has the harshest mid-game RNG bottleneck I've ever seen. I divided the game into 35 segments (S00–S34). Enemy manipulation in S19–S20 requires an exact RNG seed chain that goes all the way back to S10. The run was stuck for many days trying to figure out how to get through that bottleneck. I have no idea how hisatoki did it pre-AI.

There are some things that hisatoki did extremely well in the previous TAS (his run was a 2-minute improvement over the run before it). However he also had some serious flaws. Most notable is that although he understood that the real final boss location could be manipulated, he only manipulated it to a "better" location, not the "best" location. I also cut a large number of frames off hisatoki's movie via optimization after I got through the mid-game RNG bottleneck, particularly in S25–S34. 

**AI-written explanation:**

**Technical Analysis and Chronological Breakdown of This TAS of Milon's Secret Castle**

**Overview and Macro Results**

This document analyzes the engineering, state coupling, route geometry, and chronological execution of this TAS of *Meikyuu Kumikyoku* (J) (*Milon's Secret Castle*, 1986; CNROM Mapper 3, 32 KB PRG-ROM, 32 KB CHR-ROM) against the previous TAS.

From power-on to the last input needed to reach the ending, this TAS runs **19,022 frames** (5:16.51 at 60.098814 fps NTSC), beating the previous TAS (19,706 frames; 5:27.89 NTSC) by **684 frames** (**11.381 seconds** NTSC). Gains are sharply back-loaded: Acts 0–3 save 53 frames, Acts 4–5 add 63 (-116 cumulative), and the final two acts deliver **568** (83.0% of the total): **-345 in Act 6** and **-223 in Act 7**. Counting frames where **0x8E fails to advance**, this TAS logs **1,611 lag frames** versus **1,695** (**-84**). Counting **unpolled-controller frames** (zero 0x4016 reads) yields **1,551** versus **1,630** (**-79**).

**Engine Mechanics Exploited by This TAS**

*Boot seed and PRNG.* Starting a game (0x8A9B–0x8AA2) writes the authentic Maharito's top-tower room (0x15–0x18, all Map 0x08, actor 0x23 at (260,75)) once: **0x07D6=(0x8E AND 3)+0x15**. Only 0xCC61 reads it on defeat, starting ending counter 0x9E iff room 0x87 equals 0x07D6. PRNG **0xC933** increments cursor **0x07C4** (0–255) on demand and returns PRG-ROM[0x8000+cursor] XOR **0x8E**, coupling RNG to both query count and active frame count mod 256.

*Horizontal kinematics and neutral-tap acceleration.* Speed index **0x47** counts down from **0x0A** to **0x01**, indexing table 0x9C1D (0x9BB0–0x9C26) in eighths per frame: **16/8** (2.000) at 0x01, **11/8** (1.375) at 0x02–0x04, **8/8** (1.000) at 0x05–0x06, and 7/8 down to 4/8 across 0x07–0x0A. Holding direction promotes one tier every **6 grounded frames** via **0x44** (54 standstill to max). Being airborne (**0x49** nonzero) freezes 0x47 (0x9BE0), losing 45.5% speed on a 0x02 jump. Reversing resets 0x47 to 0x0A (0x9BB6) **without clearing 0x44**; neutral decays 0x47 by 1 every 3 frames. **Neutral-tap acceleration** drops one grounded neutral frame whenever **0x44=0** (0x47 in 0x02–0x09), jumping 0x44 from 0 to 2 to promote every **5 frames** with no speed loss. Late-game extensions add **max-speed phase dialing** (neutral at 0x47=0x01, 0x44=0 skips 0x44 to 2 at 16/8, priming **0x44=5** before exits or reversals for instant 0x0A-to-0x09 promotion) and the **airborne neutral-tap skip** (same 0-to-2 skip mid-air when 0x43 matches direction, 0x44=0, and 0x47 is 0x02–0x09).

*Vertical carry-over and doors.* Gravity sub-counter **0x45** (0x9B6D–0x9B9B) ticks only mid-air and survives landings and room loads; carrying 0x45 of at least 2 skips fall phase 0x49 from 7 to 8 immediately off the next ledge (-1 to -2 per shaft). Subpixel **0x48** governs 48-pixel exterior jumps: phases 1–2 gain 28 and 14 pixels, and phase 3 adds **6 pixels** *only* when launch **0x48 is 6 or 7** (0–5 miss by 1 pixel). Doors require **(world_x_lo+3) AND 0x0F below 7** (0x997C, 0x9A30), exterior animations (0x8F71, 0x9019) are fixed length, and landing frame 1 blocks jumping while ticking 0x44.

*Bubbles, hearts, and zero HP.* Wrapping kill counter **0x9D** spawns bubble pickup 0x18 (0xD052–0xD088, 0xD131–0xD153) after **((0x9B AND 3) shifted left 2)+10** kills: 10 for two slots (0x9B=0x01/0x09), 14 for three (0x0A). Selected exterior entries clear 0x9B bit 0; late interior reloads with (0xB7 AND 0x18) nonzero execute ORA 0x01 (0x8B7D–0x8B8B), mapping 0x0A to 0x0B (identical three-slot cadence). Kills drop a +8 HP heart (0x0B) iff **(PRG-ROM[0x8000+0x07C4++] XOR 0x8E) AND 3=0** (0xD08A–0xD09E), rounding up toward multiples of 8 (cap **56** in 0xB3; start **32** in 0xB2). Death (**0xD26A**) fires only on underflow, so **0 HP is alive**. Shields (**0x9C**) block one hit.

*Keys and 8-bit wrapping.* Rooms 0x01–0x08 unlock at 0x07BF=2 (0x9A50, 0xA891). Key 0x1B requires 4 room coins (0x07BD) plus 15 broken soft blocks (0x07BC, Location 0) or 5 kills (0x07BE, Location 1); shop exits clear 0x07BC/0x07BE but keep 0x07BD. Immortal spark 0x28 increments 0x07BE repeatedly. In Rooms 0x0D and 0x0C, bubble hits and heart grabs on slot 7 (**0x06C8**) wrap **modulo 256 in X and Y**, enabling off-screen kills and in-stride grabs (Y=440 matching 184).

*Boss and mini-boss clocks.* Live telemetry in room 0x1A proves damage counter **0x0615** lacks invulnerability frames and steps by **1 per bubble impact** in both movies: **14** (Boss 1), **17** (Boss 2), **20** (Boss 3), **40** (Boss 4), **48** (Boss 5), **56** (Boss 6), and **64** (Boss 7). Late bosses flip drift (0x0612: 0 right, 1 left) every **64 active frames** when **(0x8E AND 0x3F)=0**. Both mini-bosses (Rooms 0x0D, 0x0C) start a 127-frame timer at 0x0613=0x7F, take **16 hits** (0x0614 to 0x10), and tick drop timer **0x060C** only on **even 0x8E**. Damage triggers a **20-active-frame invulnerability and shoot lockout** (0x3C, 0x3D).

**Macro Route, Speed Efficiency, and Health Economy**

Three structural constraints govern the physical route. All seven bosses are mandatory: Boss 1 requires Vest 0x079D (5 coins) and Springboard Shoes/Medicine 0x079A/0x079E (10 coins) at 0x886C; Boss 2 unlocks Castle Key 0x07A0 (0x8DA8, checked at 0x99A4) and sets 0xB7 bit 6; Boss 3 opens Floor 3; Boss 6 yields Crystal Ball 0x07A8 (0xCFEB, harming mini-bosses); Bosses 5 and 4 gate key halves 0xBD=0x02 and 0x03 (0x8FCC for Boss 7); and Boss 7 opens Floor 4's top window (0x9126). An unbreakable diagonal 0x0E wall isolates Pass 1 of Rooms 0x0A/0x13/0x14 from column 21's wrap shaft, mandating two loops. Room 0x01 is mandatory because columns 14–15 in Room 0x05 block all but 6 of 28 coin blocks before the 10-coin shop at (14,6), with a one-way drop down column 16. This TAS preserves the previous visit order through S33; **0x07D6=0x18** is its lone executed macro divergence. Disassembly confirms neither 0xB6 nor 0xB7 bit 7 is checked in the Well or 0x079C shop, so Boss 2 before Boss 1 stays viable, though unexecuted here.

Across shared rooms, kinematics divide the runs. On active frames holding Left or Right, this TAS holds terminal velocity (0x47=0x01) for **4,889/14,007 (34.9%)** versus **4,449/15,177 (29.3%)**, cutting slow frames (0x05–0x0A) from 8,634 (56.9%) to **7,030 (50.2%)**, with 11/8 frames at 2,088 (14.9%) versus 2,094 (13.8%). Active rising-edge B presses nearly match (**636** versus **635**), while A presses climb from **202** to **222** for subpixel hops, gravity-phase exits, and shop speed freezes. Of 18,825 segment-aligned overlapping frames (S00–S34), **7,118 (37.8%)** differ. Health economy is tighter yet safer late: **7 hits totaling 108 damage** plus three shield breaks (finishing hitless at **20/56 HP**) versus **9 hits for 124 damage** plus four shield breaks (finishing **8/56 HP**).

**Chronological Whole-Segment Comparison**

Headers give **this TAS**'s 1-indexed inclusive frame span. Durations, deltas, and lag (stalled-0x8E, with unpolled cited only where informative) are in frames, ordered **this TAS** versus **the previous TAS**.

**Act 0: Boot and Title Screen (S00)**

**S00: Boot and Title Seed (1–244)**

Act 0 is solely S00: **244** versus **255** (**-11** cumulative; lag 45 tied, unpolled 40 tied; 86.9% diff; start 32/56 HP, 0x9B=0x00, 0x9D=0). Passing over Start on frame 21 (0x8E=0x01, seed 0x16) and frame 22 (0x8E=0x02, seed 0x17—**the previous TAS**'s target on frame 34, 0x8E=0x0E), **this TAS** presses Start on **frame 23** (0x8E=0x03). That 2-frame concession seeds **0x07D6=0x18** for optimal final boss Maharito access while opening control 11 frames earlier (245 versus 256; end 0x8E=0xC6 versus 0xD1).

**Act 1: Floor 1 Coins and Springboard Shoes (S01–S05)**

Act 1 runs **2,916** versus **2,936** (**-20**, -31 cumulative; lag **106** versus **111**, **-5**), repeating the shopping order and matching 0x9D=9 while exiting at 40/56 HP instead of 56/56.

**S01: Exterior to Room 0x01 (245–380)**

Walking from (0,27) to window (5,28) ties at **136** (**0**, -11 cumulative; lag 1 tied; 32/56 HP), bounded by startup acceleration and the 70-frame animation.

**S02: Room 0x01 Coin Farm (381–1,122)**

Twelve coins take **742** versus **745** (**-3**, -14 cumulative; lag 18 versus 19, **-1**; 0x9D=5 versus 6). Both trigger key (19,10) via five hits on immortal spark 0x28. Shifting one shot (486 to 500) yields one free heart at (193,440) for **40/56 HP**, versus two (**48/56**) previously.

**S03: Vest Shop to Room 0x05 (1,123–1,742)**

Buying Vest **0x079D** (5 coins, 7 left) to Room 0x05 takes **620** versus **621** (**-1**, -15 cumulative; lag 47 versus 46, **+1**, unpolled 41 tied; 40/56 HP). Exhaustive search proves 620 optimal: a 1-frame shop jump freezes 0x47=0x01 (-2 inside) and one exterior tap trims 2 more, netting 1 after entry alignment.

**S04: Room 0x05 Climb and Shop (1,743–2,537)**

Three coins (0x07BD=3 kept; 0 left), secret block (14,7)'s ~130-frame push, and **0x079A/0x079E** at (14,6) take **795** versus **800** (**-5**, -20 cumulative; lag 22 versus 25, **-3**; 40/56 HP). Three cleared lag frames drive the gain; two spliced free kills raise 0x9D to **7** (versus 8).

**S05: Room 0x05 Drop and Exit (2,538–3,160)**

Descending column 16, breaking 15 soft blocks with one coin (1 left) for key (30,28), and exiting (29,16) takes **623** versus **634** (**-11**, -31 cumulative; lag 18 versus 20, **-2**; 40/56 HP). Tighter drops and stairs lead Act 1; two free kills tie **0x9D=9**, while **the previous TAS** takes a third heart to **56/56 HP**, creating a 16-HP cushion into Act 5.

**Act 2: Boss 1, the Well, and Boss 2 (S06–S13)**

Act 2 runs **3,634** versus **3,646** (**-12**, -43 cumulative; lag **308** versus **312**, **-4**). Early traversal saves 12, S10 invests 7 in the mid-game RNG bridge, and S12–S13 recover all 7.

**S06: Exterior to Boss 1 Door (3,161–3,373)**

Stepping left to (21,27) takes **213** versus **214** (**-1**, -32 cumulative; lag 23 tied; 40/56 HP, 0x9D=9), tightening the hop and dialing **0x48=0** into room 0x1A.

**S07: Boss 1 and Crystal 1 (3,374–3,807)**

Boss 1 (14 hits on 0x0615, one-slot bubbles) plus Crystal 1 (0xB6=1) to Floor 2 takes **434** versus **436** (**-2**, -34 cumulative; lag 90 versus 91, **-1**; hitless, 40/56 HP), killing at offset **192** versus **194**.

**S08: Floor 2 Drop to Well (3,808–4,058)**

Dropping into Well (29,27) takes **251** versus **257** (**-6**, -40 cumulative; lag 23 versus 25, **-2**; hitless, 40/56 HP), trimming 4 active and 2 lag frames across 13 edits.

**S09: Room 0x0E, Dark Well Top (4,059–4,256)**

Blind Room 0x0E (palette 3 blanked, no Lantern) to Room 0x10 takes **198** versus **201** (**-3**, -43 cumulative; lag 17 tied; hitless, 40/56 HP) via tighter descent momentum.

**S10: Room 0x10, Well Mid (4,257–4,527)**

Reaching Room 0x0F takes **271** versus **264** (**+7**, -36 cumulative; lag 19 tied; hitless, 40/56 HP, 0x9D=9), both taking shield **0x9C=1**. Two 1-frame pauses (4,469 and 4,504) lock the **six-byte exit tuple** anchoring the S10–S20 RNG bridge: **0x07C4=0x7B, 0x8E=0x95**, 0x44=0, 0x45=0, 0x46=1/8, 0x48=6.

**S11: Room 0x0F to Boss 2 (4,528–5,713)**

The trek to Boss 2 ties at **1,186** (**0**, -36 cumulative; lag 21 tied). Both unlock **two-slot bubbles (0x9B=0x01)**, exit **0x9D=2**, break two shields (replacing S10's), and take two 8-HP hits (**24/56** versus **40/56**). Five shifted shots and a reworked wait hold exact entry **0x07C4=0x34, 0x8E=0x22** (0x44=2, 0x46=4/8, 0x48=2).

**S12: Boss 2 and Castle Key Shop (5,714–6,190)**

Boss 2 (17 hits on 0x0615), Crystal 2 (0xB6=2), and **Castle Key 0x07A0** take **477** versus **483** (**-6**, -42 cumulative; lag 96 versus 97, **-1**, unpolled 94 tied; hitless, **24/56 HP**, 0x07C4=0x4C). Killing 1 frame later (offset **141** versus **140**), a higher crystal catch and **86-frame** shop clear recover almost all of S10.

**S13: Room 0x0F Exit (6,191–6,794)**

Climbing to exterior (29,26) takes **604** versus **605** (**-1**, -43 cumulative; lag 19 tied; 80.8% diff; **0x9B=0x09** via Boss 2's 0xB7 bit 6, 0x9D=2, 0x07C4=0xB6). Both take two 8-HP hits (**8/56** versus **24/56**); reworked fall pacing and seven shifted shots reclaim -43.

**Act 3: Special Key, Boss 1 Revisit, and Boss 3 (S14–S17)**

Act 3 runs **1,602** versus **1,612** (**-10**, -53 cumulative; lag **166** versus **167**, **-1**), debuting exterior neutral-tap acceleration before S17 buys Act 4 alignment.

**S14: Special Key Shop (6,795–7,370)**

Collecting free **Special Key (0x079C=1)** at (13,26) takes **576** versus **586** (**-10**, -53 cumulative; lag 25 tied; hitless, 8/56 HP) purely via neutral-tap acceleration.

**S15: Boss 1 Empty Revisit (7,371–7,719)**

Sprinting empty Boss 1 (97 inside) to Floor 2 takes **349** versus **352** (**-3**, -56 cumulative; lag 25 tied; 8/56 HP, 0x07C4=0xC3) through neutral-tap acceleration.

**S16: Floor 2 to Boss 3 Door (7,720–7,993)**

Crossing Floor 2 to (26,23) takes **274** versus **280** (**-6**, -62 cumulative; lag 26 versus 27, **-1**; hitless, 8/56 HP), entering at **0x47=0x01**, 0x48=5, **0x07C4=0xC8**.

**S17: Boss 3 and Crystal 3 (7,994–8,396)**

Boss 3 (20 hits on 0x0615) and Crystal 3 (0xB6=3) to Floor 3 take **403** versus **394** (**+9**, -53 cumulative; lag 90 tied; hitless, **8/56 HP**, **0x07C4=0xE0**). Boss 3 dies 3 frames *sooner* (**137** versus **140**) via a 1-frame dodge, but a **6-frame post-kill wait** aligns **0x48=6** (enabling S18's -15 climb) and **0x07C4=0xE0** (Boss 3 queries 0x07C4 only ~3 times per 40 frames, so entering low would cost over 100 stall frames).

**Act 4: Floor 3 Ascent, RNG Coupling, Boss 6, and Crystal Ball (S18–S21)**

Act 4 runs **1,820** versus **1,841** (**-21**, -74 cumulative; lag 162 tied), closing the **S10–S20 RNG bridge**: S19–S20 depend solely on Room 0x0B entry at **frame 8,751** (**0x07C4=0xE6, 0x8E=0x46**, plus 0x44–0x48). Across **321 nonzero (delta-0x8E, delta-0x07C4) perturbations** at S18 exit, **0 of 321** survive verbatim S19–S20; everything afterward decouples.

**S18: Floor 3 to Room 0x0B (8,397–8,751)**

Climbing to Room 0x0B (27,8) takes **355** versus **370** (**-15**, -68 cumulative; lag 21 tied; hitless, 8/56 HP, 0x9D=2). S17's **0x48=6** clears the 48-pixel ledge in one jump under neutral-tap acceleration. Since plain Up zeroes 0x44/0x46, a 1-frame idle plus **Right+Up** preserves subpixels alongside **0x07C4=0xE6, 0x8E=0x46**; entry resets 0x9B to **0x08**.

**S19: Room 0x0B to Room 0x12 (8,752–9,237)**

Falling to Room 0x12 ties at **486** (**0**, -68 cumulative; lag 17 tied; 0x9B=0x08, 0x07C4=0xF4). Unchanged fall inputs stay hitless, logging **5 kills (0x9D: 2 to 7)** and **two +8 HP hearts** (9,207 and 9,212) to hit **24/56 HP** (versus 40/56)—the minimum needed for S20.

**S20: Room 0x12 to Boss 6 Door (9,238–9,565)**

Room 0x12 takes **328** versus **336** (**-8**, -76 cumulative; lag 25 tied; 0x07C4=0x05): one neutral frame midway saves 4, and Y=440 neutral-tap acceleration plus a re-timed shot saves 4. Eight kills (13 across S19–S20; exit **0x9D=5**) restore **two-slot bubbles (0x9B=0x09)** at 9,363. After breaking a fresh shield, a **24-HP damage boost at 9,468** hits **literal 0/56 HP** without dying under 0xD26A (versus 40 to 16, exit 32/56), before a corridor heart restores **8/56 HP**.

**S21: Boss 6 and Crystal Ball Shop (9,566–10,216)**

Boss 6 (**56 hits** on 0x0615, left-side vulnerable only), Crystal 4 (0xB6=4), and **Crystal Ball 0x07A8** take **651** versus **649** (**+2**, -74 cumulative; lag 99 tied, unpolled 96 tied; hitless on **8/56 HP** versus 32/56, 0x9B=0x09, 0x9D=5). Alternating Up+B and B avoids 25-frame slot clogs, killing at **308** (5 faster than 313). Catching Crystal 4 mid-air at (150,130) exits at 0x47=0x01, 0x48=3; a 1-frame jump in the **87-frame** shop intentionally spends **+2** over an alternate 10,214 exit (0x48=2) to carry **0x48=6**, saving 6 in S22.

**Act 5: Room 0x08, Boss 5, and Key Half 1 (S22–S25)**

Act 5 runs **3,074** versus **3,116** (**-42**, -116 cumulative; lag **265** versus **280**, **-15**), staying entirely **hitless** and flipping the HP ledger permanently positive (24 versus 16).

**S22: Exterior to Room 0x08 (10,217–10,443)**

Running (27,16) to Room 0x08 (22,13) takes **227** versus **229** (**-2**, -76 cumulative; lag 21 tied; hitless, 8/56 HP, 0x9D=5). S21's **0x48=6** clears Y=248 to 200 in one 15-frame jump under neutral-tap Left acceleration, entering at **0x47=0x01** (versus 0x02) and resetting 0x9B to **0x08**.

**S23: Room 0x08 to Boss 5 Door (10,444–11,313)**

Room 0x08 takes **870** versus **895** (**-25**, -101 cumulative; **lag 20 versus 30, -10**; hitless, **8/56** versus **40/56**, **0x9B=0x09**, 0x9D=0). Five in-stride kills (no free hearts exist on this seed) restore **0x9B=0x09** on Y=440. A **4-frame neutral pause** reaches push block (434,392) clear of rising flame 0x0A for an unbroken push (breaking at 810 versus 828), cutting **10 active lag frames**.

**S24: Boss 5 and Crystal 5 (11,314–11,835)**

Boss 5 (**48 hits** on 0x0615) and Crystal 5 (0xB6=5) into Room 0x0D take **522** versus **499** (**+23**, -78 cumulative; lag 93 versus 94, **-1**, unpolled 92 tied; 78.0% diff; **hitless, 8/56 HP**, 0x9D=0). This is the run's lone major combat concession, dictated by HP: **the previous TAS** spent a **28-HP damage boost** (40 to 12/56, frame 11,560) to kill at 268. Forced hitless, **this TAS** runs **two consecutive 64-frame direction flips** (offsets 108 and 236; 0x8E=0x00, 0x80): stepping to X=177 ahead of Boss 5 at 176 delays its opener shot, two jumps land 32 hits, matching X=180 triggers flip two, and Jump 3 finishes at **281** (boss (202,90)). Mid-air pickup of Crystal 5 (spawning 127 later at X=210) splits +23 into **+13 kill delay** (281 versus 268) plus **+10 crystal fall** from higher defeat (Y=90 versus 109).

**S25: Room 0x0D Mini-Boss and Key Half 1 (11,836–13,290)**

Securing **Key Half 1 (0xBD=0x02)**, exiting Room 0x0D, and dropping on Floor 2 to Boss 3 takes **1,455** versus **1,493** (**-38**, -116 cumulative; **lag 131 versus 135, -4**, unpolled 128 versus 131, **zero active Room 0x0D lag**; **hitless, 8 to 24/56 HP** versus an 8-HP hit ending **16/56**; **0x9D=4** tied). Every stretch wins: the upper run hits 0x0613=0x7F at 362 versus 379 (-17) with Kill 1 and Heart 1 (8 to 16); the hardware-floor 16-hit mini-boss kill lands at **518** (trigger+156 versus +157), flanked by **two free 8-bit Y-wrap kills** on slot 7; Key Half 1 triggers at **772** (kill+254 even-0x8E tick, -18), carrying 0x47=0x04 across the 89-frame freeze; the left shaft skips row 16 (Y=232) via mid-air crumble (-8), takes **wrap Kill 4**, and scoops **Heart 2 (16 to 24) at full speed via Y-wrap** (Y=440 matching 184 mod 256); and Floor 2 hits its 208-frame beam-searched floor (-5, 1 landing lag).

**Act 6: Third-Floor Maze, Boss 4, and Key Half 2 (S26–S30)**

Act 6 runs **4,057** versus **4,402** (**-345**, -461 cumulative, -7.671 seconds NTSC; lag **407** versus **419**, **-12**). Two geometric shortcuts, 0x45 carry-over, triple bubbles, and wrap hearts yield over half the movie's total saving.

**S26: Boss 3 Second Visit and Upper-Awning Shortcut (13,291–13,656)**

Crossing empty Boss 3 to Room 0x0A (5,8) takes **366** versus **418** (**-52**, -168 cumulative; lag 22 versus 23, **-1**, zero active; hitless, 24/56 versus 16/56, 0x9B=0x08 restoring to 0x09 seventeen frames later, 0x9D=4). The empty chamber hits its **117-frame** floor (-4), dialing 0x44=4 via three free max-speed neutral taps (0x46=1/8, 0x47=0x01, 0x48=7). Outside, replacing the drop from Y=168 to 200 and re-climb (297, 1 scroll lag), **this TAS** takes the **upper Y=120 awning shortcut** (249, **-48**; **-40** over an optimized 406 lower climb): leaping up-left on the first control frame after the 90-frame walk-out (15-frame hold), neutral-tapping left to unique launch (integer X=131, 0x46=7/8, real X=130+1/8), threading a strict **5-frame gap jump** (6 bonks Y=92) onto ledge (integer X=92, 0x46=3/8), dialing **0x44=5**, and entering right-side (pre-trigger integer X=84, 0x46=5/8) into the 71-frame animation. Uncapped BFS rules out 365 from all three 117-frame exits; 2,187-path enumeration fixes 0x46=0/8 exit.

**S27: Third-Floor Maze Pass 1 (13,657–14,453)**

Descending Rooms 0x0A, 0x13, and 0x14 takes **797** versus **812** (**-15**, -183 cumulative; lag 54 tied, zero active; **3.9% diff**—24 neutral taps, 1 dial tap, 4 added shots, 2 removed; hitless, **24 to 32/56** versus 16/56, **0x9D: 4 to 8** versus 6), saving 6, 5, and 4. Hitting 0x47=0x01 on Room 0x0A's last top-ledge pixel (159+3/8), **this TAS** *deliberately* exits undialed at **0x44=4** (0x46=3/8), tying 0x44=5's 280-frame Room 0x13 while giving S28 max **16+7/8** with **0x44=5** (versus 1). Kill 2's two-frame earliest window in Room 0x13 spawns an extra third enemy near the exit (3 free kills, 1 heart), and Room 0x14 adds the sole hitless blocker kill.

**S28: Third-Floor Maze Pass 2 (14,454–15,425)**

Loop two to Boss 4 takes **972** versus **1,013** (**-41**, -224 cumulative; lag 90 versus 91, **-1**, zero active; hitless, **32 to 56/56 max** versus 32/56, **0x9B=0x0B**, **0x9D=0**), saving 7, 11, 17, and 6 across four rooms. With eight neutral taps per stretch, **cross-room 0x45 carry-over** via a 4-frame exit jump passes **0x45=2** into Room 0x14 (-1) and a 12-frame upper exit jump passes **0x45=4** back into Room 0x0A (-2). Room 0x0A farms 4 kills and 3 hearts straight to **56/56**; Room 0x13 adds Kill 5; Room 0x14 lands the **14-kill rollover (0x9D: 13 to 0)** and grabs item 0x18 five frames later (**0x9B: 0x09 to 0x0A**, triple bubbles), wraps vertically (0x8B89 ORs bit 0 to **0x0B**), breaks three upper-right bricks in stride, and dials **0x44=5** into Boss 4.

**S29: Boss 4 and Crystal 6 (15,426–15,875)**

Boss 4 (**40 hits** on 0x0615, unflipped leftward) and Crystal 6 (0xB6=6, 0xB7=0xFC) take **450** versus **458** (**-8**, -232 cumulative; lag 93 versus 94, **-1**, unpolled 92 tied; **1 projectile hit for -16 HP at 15,588 leaving 40/56**, versus -24 leaving **8/56**; 0x9B=0x0B). Pruning clogging shots and phase-locking Jump 2 kills at **196** (boss (130,134), **14 earlier** than 210), beating 451 hitless (0x44=4, 0x45=1) and 455 flipped while exporting **0x44=5, 0x45=2**. Crystal 6 is caught 1 frame after spawn at 0x47=0x01, exiting (224+2/8,168).

**S30: Room 0x0C Left-Chasm Skip, Mini-Boss, and Key Half 2 (15,876–17,347)**

**Key Half 2 (0xBD=0x03)** and return via Room 0x0D and Floor 2 to Boss 3 take **1,472** versus **1,701** (**-229**, largest executed gain; **-461** cumulative; **lag 148 versus 157, -9**, active lag **10 to 1**; **hitless, 40 to 56/56 max** versus 16/56; **0x9C=0**, 0x9D=3 versus 2).

The **left-chasm skip alone saves 213**: leaping from (77+6/8,72), exposing hidden block (11,9) mid-air via Right+Down+B one frame before catching its half-tile (164+3/8,128), hopping to row 6, using a **two-hop terminal exit** so the right shaft starts at fall phase 0x49=10 (-2), and sniping slot 7 to wipe out **all 8 scroll-seam lag frames**. **Shield 0x9C is skipped intentionally**: pickup 0x43 floats 30 pixels below row 6, forcing at least **+19**. Instead, the fixed 253-frame wait farms **two free wrap hearts**: wrap-killing slot 7 for Heart 1, killing the 16-hit mini-boss at **524** (trigger+155, odd 0x8E=0xFF locking Key Half 2 to even-parity 777; even 523 ties), delaying Heart 1 to 0x8E=0x81 (40 to 48) for minimum respawn timer 0x04, wrap-killing slot 7 again, grabbing Key Half 2 **216 early** (777 versus 993, 315+7/8), scooping Heart 2 **mid-air (48 to 56/56)**, and blasting exit bricks (28,23)/(28,24) in stride. Remaining splits save 3, 6, 5, and 2: entering Room 0x0D on even 0x8E=0x76 yields a shotless sprint exiting **0x44=5, 0x45=1**, stepping Floor 2 Y from 343 to 347 to **skip the PY=346 scroll-seam lag frame** (1 active versus 2) and hand 0x44=5 to S31.

**Act 7: Boss 7, the Final Tower, and Direct Maharito (S31–S35)**

Act 7 runs **1,675** versus **1,898** (**-223**, closing at **-684 cumulative**, **-11.381 seconds** NTSC; **lag 152 versus 199, -47**, over half the run's lag cut).

**S31: Boss 3 Third Visit to Boss 7 Door (17,348–17,677)**

Reaching Boss 7's door (13,8) takes **330** versus **343** (**-13**, -474 cumulative; lag 25 tied, zero active; hitless, 56/56 HP, 0x9B=0x0B, 0x9D=3). Inside the **117-frame** chamber (-4), a **free 14-frame hop** at max speed shifts **0x48 from 1 to 6** for Floor 3's 48-pixel jump, paired with a dial tap for **0x44=5**. Outside (-9), **this TAS** drops the 4-frame left setup step, neutral-taps right, fires **one free Right+B bubble at 223** (cleared pre-entry) solely to shift alignment and **cut 1 room-load lag frame on S32 frame 2**, and triggers the door at (205+7/8,120) as 0x47 hits **4** (0x44=0, subpixel 7/8 versus 0x47=5, 1/8). Exact BFS proves 329 needs chamber exit subpixel at least 6/8, unreachable at 117 (unique 2/8).

**S32: Boss 7 and Crystal 7 (17,678–18,151)**

Boss 7 (**64 hits** on 0x0615) and Crystal 7 (0xB6=7, 0xB7=0xFE) to Floor 4 take **474** versus **545** (**-71**, -545 cumulative; **lag 90 versus 96, -6**, zero active versus 6; 85.4% diff; **1 intentional hit for -36 HP at 17,797 dropping 56 to 20/56**, versus breaking S30's shield; 0x8E=0xC6). Spending S30's free 56/56 HP, **this TAS** takes **body contact at offset 120** and rides 20-frame invulnerability (0x3C) to match X=167 on **offset 123** (0x8E=0xC0), **flipping Boss 7 rightward 68 frames earlier (123 versus 191)**. Four jumps plus 2 grounded hits land **64/64 B shots (100.0%** versus 89 B), firing shot 64 on 235 while drifting left to kill at **243** (versus 314, **-71**). Alternatives trail badly: 1-hit projectile (34/56, flip 187) kills at 280 (527 tested, 511 floor); hitless (56/56, flip 187) at 291 (528 tested, 522 floor). Jump 5 grabs Crystal 7 at earliest **371** (kill+128, 210+7/8, 0x47=0x01), exiting **474** (kill+231 floor) at 224+7/8, **0x44=5, 0x45=1, 0x48=7**.

**S33: Floor 4 Exterior to Top Window (18,152–18,348)**

Crossing two tiles to (18,4) takes **197** versus **201** (**-4**, -549 cumulative; lag 21 tied, unpolled 18 tied; **94.9% diff**, run high; hitless, 20/56 HP, 0x9B=0x08 restoring to 0x0A at S34+16). Between locked 90-frame exit and 70-frame entry animations (+1 lag), **36 active frames** (versus 40) neutral-tap twice to 0x47=7 before jumping. Uncapped BFS proves 196 needs entry 0x48 of 5 or less (locked at 7). Among 76 legal exits, two free tie-breakers tune S34: an **apex A tap** shifts (0x45,0x48) from (0,7) to **(2,5)** (-1 to Y=360), and a **3-frame late-air neutral coast** pulls landing from 286+4/8 to **285+5/8** (window 285–291), keeping **0x44=3** while upgrading Room 0x18 spawn X from 16+4/8 to **16+5/8**.

**S34: Room 0x18 Climb and Direct Maharito Kill (18,349–19,022)**

Climbing Room 0x18 from (1,27) and defeating **authentic Maharito** (32 hits, 0x9E: 0 to 1) takes **674** versus **518** (**+156** isolated S34 comparison, -393 cumulative; **674 versus 809 with S35, -135**; **lag 16 versus 36, -20**—16 load, **0 active**—and **-41 combined** versus 57; **hitless, 20/56 HP**; final (275+4/8,35), Maharito (294,50), 0x8E=0xD8, 0x07C4=0x18).

The **right shaft is the only passable entrance** to Maharito's chamber. Left outer column 8 breaks only at (8,7) under solid (8,6), and inner column 10 only at (10,4) between solid (10,3) and (10,5), blocking every jump at X=146 even if column 8 opens. Only the right walls hold two-tile breakable pairs: **(23,2)/(23,3)** and **(21,4)/(21,5)**. **The previous TAS** climbed left (20 slower to Y=104) solely to exit onto Room 0x17's upper right ledge for its 0x17 seed.

Landing Y=104 hitless at **435** (453+1/8), **this TAS** rolls pattern **0x29** (0x07C4: 0xFC to 0xFD, vulnerable **598**; earlier 0x25 hit Y=72 thirty-six frames later with no hitless throne landing, and lower patterns were unreachable), breaks all four right-wall bricks, and drops to Y=72 at **534** (348+5/8). A 6-frame jump left at **570** from (323+7/8,72)—peaking Y=29, 1 pixel under the Y=28 clamp—scores **5 aerial pre-hits** (598, 599, 602, 603, 609) before landing on the raised left throne (Y=72 up to X=271; Y=88 right) at **610** (266+2/8,72), staying hitless to avoid the 20-frame lockout. A **non-contiguous dodge jump** at 616 (Left+A, Left, Left, Left+A, neutral A, Left) clears the (251,45) projectile at 623 (250+3/8,45). Turning right at **622**, Milon fires **27 consecutive even-frame rising-edge shots** through **674** (23 same-frame, 4 one-frame-flight; 8-frame jump at 664), chasing X=268 to 294. First hit to kill spans **76 frames** (versus **93**) with **32/32 combat accuracy (100.0%; 49 total B)** and zero wait. Unpruned exact BFS across 611–623 over all five optimal 570 sprint phases proves a 621 volley (673) impossible: phases 0 and 3 yield zero survivors, while all 38 survivors on phases 1, 2, and 4 hit Y=43 or numerically lower (visually higher) at 623, coasting to Y=30 or smaller by 633 against Maharito at Y=48 and overshooting shot 12 onward. Input terminates on **frame 19,022** with **lone bit-minimal B** (wire 0x02, RAM 0x08 bit 0x40).

**S35: Room 0x17 Detour and Maharito (Eliminated)**

Skipped outright in this TAS: **0** versus **291** (**-291**, closing **-684 cumulative**; **lag 0 versus 21**, closing **-84 stalled-0x8E**, **-79 unpolled**). Seeded to 0x17 on frame 34, **the previous TAS** entered through identical right-wall pairs, fought from the right as Maharito drifted left, and took an 8-HP hit on 19,628 to end **8/56 HP**.
