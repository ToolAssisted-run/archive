This TAS (27:20.03) is the first for *Casino Kid*. The current RTA record is [35:03 by TascoDLX](https://www.speedrun.com/casino_kid/runs/7z07ojjy). Using RTA timing, this run would be **27:12.694**.  Thus this run is faster by approximately 470.306 seconds (7 minutes, 50.306 seconds) or 28,265 frames.

*Casino Kid* is an RPG set in a Vegas casino. The battle system uses Blackjack and Poker. The game ends when the Casino King goes bankrupt. The Kid must beat 16 opponents before facing the King.

The game is extremely PRNG heavy, making it unpleasant for human players (hence no previous TAS and few RTA runs), but it's ideal for an AI.

**AI-written explanation:**

This TAS completes the NES game *Casino Kid* from power-on to the final button press in **98,564 frames**, or **27 minutes and 20.03 seconds** at standard NTSC speed (60.0988 frames per second). Thirty frames later, the game triggers the ending credits. Along the way, this TAS walks **524 tiles**, plays **145 hands of cards**, defeats all **17 mandatory opponents** (eight Blackjack dealers, eight Draw Poker players, and the Casino King), and grows a **$500** starting bankroll into **$2,000,000**.

To an ordinary viewer, a speedrun of a casino game looks like an absurd streak of blind luck—landing Blackjacks on demand, watching Poker rivals fold for no reason, and weaving through a crowded casino without bumping into anyone. Under the hood, there is zero luck. Every card dealt, every step taken by a wandering guest, and every bet placed by the computer is engineered.

Before stepping onto the casino floor at frame 0, three simple rules of the NES hardware and *Casino Kid*'s code explain how this TAS controls everything that happens.

**The Three Hidden Engines Behind This TAS**

First is the game's **random number generator (RNG)**. Computers are not truly random. Instead, *Casino Kid* stores a single number from 0 to 255 in memory and adds 1 to it on every single frame (about 60 times per second), wrapping back to 0 after 255. Whenever the game needs a random event—shuffling a deck or deciding whether a guest takes a step—it plugs that number into a simple multiplication formula. Because the counter ticks up by 1 every frame, waiting a tiny fraction of a second before pressing a button completely changes the cards dealt. Even better, when shuffling cards, the game ignores the highest bit of that 0-to-255 counter. That means numbers 128 apart (like 10 and 138) produce the *exact same* deck. Across the entire cartridge, there are only **128 unique starting decks** possible for any deal. This TAS uses custom searches to test all 128 decks and pick the absolute fastest one.

Second is the game's **two-frame menu debounce**. On any menu or betting screen, the game ignores a single-frame tap; you must hold a button for **two consecutive frames** before it registers. That quirk sets the rhythm of every menu in the run, because waiting in a dialog box shifts the RNG counter in steps of two frames at a time.

Third is the **100%-funded route philosophy**. *Casino Kid* has two independent ladders of eight opponents—Blackjack and Draw Poker—and you must beat all 16 before the game unlocks the Casino King. You can mix and match both ladders in any order. Walking the shortest path between all 16 opponents (438 tiles) seems fastest, but mathematical modeling proved it is a massive trap. The fastest way to beat Poker players and high-roller Blackjack dealers is an **All-In** hand, which wipes them out in one shot only if you walk in with *more cash than they have*. The shortest walking route leaves you underfunded for four Poker matches, forcing extra slow showdown hands that waste over 100 seconds. Instead, this TAS adds 62 extra walking steps (about 16.5 seconds) to bounce between Blackjack and Poker so you are **100% funded** for every opponent—saving roughly **88 seconds** overall. It also exploits a major map quirk: beating a Blackjack dealer leaves you at their table, whereas beating a Draw Poker player **teleports you for free** back to the southeast hub at tile (49, 39).

**Intro: Power-On to First Step (Frames 0 to 461 — 7.67 seconds)**

The intro is proven frame-exact optimal. Pressing Start on frame 284 is ignored; **frame 285** is the earliest frame the title screen accepts. The second Start prompt ignores frame 340 and accepts **frame 341**. A minimal four-frame A-button press from **frames 391 to 394** skips the opening scene, the casino floor finishes loading at **frame 415**, and the player takes their first step at **frame 461** (7.67 seconds), spawning at tile (18, 17) with **$500**.

**How Walking and Talking Work on the Casino Floor**

Every walk in this TAS obeys three strict rules built into the overworld code.

First is the **16-frame tile rule and zero-frame turning**. Moving one tile takes exactly **16 frames**. Waiting until a step finishes before pressing a new direction loses a frame on every corner. Because the game checks your controller halfway through a step (from frame 8 onward), this TAS buffers every turn on frame 8, pivoting with **zero lost frames** at the exact speed limit of 16 frames per tile.

Second is **stationary dealers versus wandering Poker players**. All eight Blackjack dealers stand still behind fixed tables, while all eight Poker players and background patrons wander randomly around the floor as solid obstacles driven by the RNG counter. Rather than following a static map, this TAS uses **space-time pathfinding** that predicts every moving person's future position on every frame, slipping past crowds without stopping and intercepting Poker players at the exact tile they are about to reach.

Third is the **16-frame talk boundary**. Pressing A next to an opponent latches the input, but the conversation will not begin until *both* your character and every moving person on screen finish their current step. That quantizes talking into 16-frame windows. Buffering A during the final step hits the earliest possible window, whereas missing a boundary by one frame costs a full 16 frames.

**Opponent 1: Blackjack #0 — Lisa (Frames 461 to 3,404; $500 to $1,000)**

This TAS opens by marching south and east to **Lisa**, the first Blackjack dealer. The **52-tile** walk from (18, 17) to (35, 42) takes **898 frames** (14.94 seconds) with zero blocked frames, arriving at frame 1,294 and entering Blackjack at **frame 1,359**.

Lisa has **$500** with a $100 max bet, and this TAS wipes her out in **2,045 frames** (**34.03 seconds**) across **3 hands** using two core Blackjack techniques.

The first is **Greeting-Dialog Shoe Manipulation**. In *Casino Kid*'s Blackjack, the 52-card shoe is shuffled *once*, right after the dealer's greeting text ends (about 374 frames after entering the screen)—delaying at the bet screen later never changes the cards. Waiting in the casino hallway before talking is clunky because of the 16-frame talk boundary, so this TAS enters immediately with zero overworld delay and pauses for **177 idle frames** inside Lisa's greeting dialog, where the two-frame menu rhythm steps cleanly through the decks. That pause snipes **seed $42**—proven by an exhaustive 128-deck search to be the **#1 fastest shoe in the game** for Lisa, beating the runner-up by 90 frames.

The second technique is the **Dialog Hold and Menu Release Trap**. Holding A blasts through text boxes with zero delay, but right before an action menu opens (Stand, Hit, Split, Surrender, Double), the code freezes until every button is released. This TAS holds A through every text box and releases it on the exact frame before the menu check for zero stall frames.

On seed $42, Hand 1 deals a **Natural 21** (paying 1.5x the $100 bet for **+$150** while skipping both your menu and the dealer's turn), Hand 2 is a **$100 Double Down** (**+$200**), and Hand 3 is a **$100 Double Down knockout** (**+$150**). Better yet, the game's **bet memory** remembers your $100 wager on Hands 2 and 3, eliminating extra bet scrolling. Lisa falls at **frame 3,404**, doubling the bankroll to **$1,000**.

**Opponent 2: Blackjack #1 — Martha (Frames 3,404 to 7,768; $1,000 to $2,000)**

Next, this TAS walks northwest to **Martha**. Finishing Lisa so quickly clears a wandering patron from the hallway, yielding the exact **30-tile** static shortest path from (35, 42) to (21, 36) in **584 frames** (9.72 seconds), entering Blackjack at **frame 3,988**.

Martha has **$1,000** with a $100 max bet. Testing all 128 decks proved that normal play crushes the 10-burn All-In strategy here (which takes 4,716 frames). Pausing **197 idle frames** in Martha's greeting dialog locks in global **#1 seed $56**, winning in **3,780 frames** (**62.90 seconds**)—saving **936 frames (15.57 seconds)**. Across **6 hands**, this TAS plays Double (+$200), Double (+$200), Hit-to-Stand (+$100), Double (+$200), Stand (+$100), and Double knockout (+$200). Although splitting and doubling can win $400 in one hand, playing two split hands takes ~1,275 frames, making fast Double Downs and Stands quicker per dollar on a dream shoe. Martha falls at **frame 7,768**, lifting cash to **$2,000**—enough to fully fund our first Poker opponent.

**Opponent 3: Poker #1 — Joseph (Frames 7,768 to 13,716; $2,000 to $3,000)**

Now the Draw Poker ladder begins with **Joseph**. Because Joseph wanders, live space-time pathfinding guides a **49-tile** walk from (21, 36) to (57, 41) in **1,114 frames** (18.54 seconds), meeting Joseph at (58, 41) and entering Draw Poker at **frame 8,882**.

Joseph has **$1,000** (ante $10, max bet $100), and this TAS beats him in **4,834 frames** (**80.43 seconds**) by folding nine straight hands before winning on Hand 10. That seemingly bizarre strategy exists because of a hard turn-bet cap in the Poker code: your Call plus Raise on a single turn can never exceed the max bet (10x the ante). Even hitting all three raises on both betting rounds caps any single normal hand at **4.1 times the max bet** ($410 against Joseph), forcing at least **three slow multi-raise hands** (~7,900 to 8,600 frames, over two minutes).

However, every casino Poker opponent has a hidden **Hand 10 Automatic All-In**: after 9 completed hands, on Hand 10, if you have more money than your opponent, the game offers an instant All-In showdown for their entire stack, skipping all betting. Walking in funded ($2,000 vs. $1,000) lets this TAS burn Hands 1 through 9 as fast as possible. The quickest burn is an **opponent auto-fold** (~378 to 382 frames), where Joseph acts first and folds immediately; when the player acts first, pressing B on the bet selector triggers an instant fold (~468 to 533 frames). Across nine hands, this TAS manipulates **4 opponent auto-folds** and **5 instant player folds**, then spends a 26-frame delay on Hand 10 (**46 frames** of total RNG delay) for a stand-pat All-In win. Arriving funded saves **1,912 frames (31.81 seconds)** over fighting Joseph with $500. Joseph falls at **frame 13,716** (bankroll **$3,000**), triggering the **Free Poker Warp** back to (49, 39).

**Opponent 4: Blackjack #2 — Tom (Frames 13,716 to 18,552; $3,000 to $5,000)**

From the (49, 39) warp hub, this TAS walks northeast **29 tiles** (exact static minimum) to **Tom** at (59, 20) in **561 frames** (9.33 seconds), entering Blackjack at **frame 14,277**.

Tom holds **$2,000** with a $100 max bet—a 20-to-1 ratio—crossing the **Blackjack Strategy Crossover**. Normal Double Down or Split-Double play would take nearly 5,000 frames, so this TAS switches to the **10-Burn plus Select All-In** strategy. Once 10 hands are completed, pressing **Select** on Hand 11 challenges the dealer to an All-In, which all eight dealers accept 100% of the time. Because an All-In Natural 21 only pays 1-to-1, you must carry at least as much cash as the dealer—easy with $3,000 against Tom's $2,000.

To burn 10 hands at top speed, this TAS bets the $10 minimum and chains fast **Surrenders** (~368 frames) with even faster **Natural 21s** (**263 frames** mid-match, skipping both the menu and dealer turn) while avoiding dealer Aces that trigger slow 67-frame Insurance prompts.

Tom's match also introduces **Dynamic Mid-Match Reshuffle RNG**. Because 10 hands use more than **33 cards**, the shoe automatically reshuffles mid-match—on **Hand 9** against Tom—opening a *second* independent RNG window. This TAS pauses **149 idle frames** in Tom's greeting dialog for a fast first eight hands, then delays just **16 frames** at the Hand 9 bet prompt right before the reshuffle. That re-seeds the second shoe for a blazing **385-frame Natural 21 All-In knockout** on Hand 11, saving **224 frames**. Tom falls in **4,275 frames** (**71.13 seconds**) at **frame 18,552**, raising cash to **$5,000**.

**Opponent 5: Poker #2 — Stephen (Frames 18,552 to 24,038; $5,000 to $7,000)**

Heading west from Tom's table, **Stephen** actually wanders east toward us, trimming the walk to **28 tiles** (one tile shorter than his spawn) in **778 frames** (12.95 seconds), entering Poker at **frame 19,330**.

Stephen has **$2,000** (ante $20), easily funded by our $5,000 bankroll, and falls in **4,708 frames** (**78.34 seconds**) via 9 instant folds and a Hand 10 All-In.

Stephen's match introduces **Global Beam-Search Dynamic Programming** for Poker. Optimizing one hand at a time ("greedy" search) often falls into a trap: taking zero delay on an odd hand can leave the RNG in a poor state for the next hand, forcing a long wait or losing an opponent auto-fold. Instead, this TAS tracks the **top 16 to 20 best RNG states** after *every* hand, solving all 10 hands as one connected puzzle. Spending just **48 frames** of micro-delays across the match saves **54 frames** over greedy play. Stephen falls at **frame 24,038** (bankroll **$7,000**), warping back to (49, 39).

**Opponent 6: Blackjack #3 — Harry (Frames 24,038 to 27,561; $7,000 to $15,000)**

From (49, 39), this TAS walks north **23 tiles** (exact static minimum) in **469 frames** (7.80 seconds) to **Harry** at (52, 27), entering at **frame 24,507**.

Harry holds **$8,000** with a **$1,000 max bet**. (A small quirk lets you scroll the bet meter past $1,000, but pressing A rejects anything over $1,000.) At an 8-to-1 ratio, normal play crushes the 11-hand All-In line, and an exhaustive 128-deck search confirmed no two- or three-hand Split-Double line beats four Double Downs. Pausing **179 idle frames** in the greeting dialog snipes global **#1 seed $68** for **4 consecutive Double Downs** (+$2,000 each) in **3,054 frames** (**50.82 seconds**)—finishing in under 33 cards with zero reshuffles! Harry falls at **frame 27,561**, jumping the bankroll to **$15,000**.

**Opponent 7: Poker #3 — Ted (Frames 27,561 to 32,589; $15,000 to $18,000)**

Exiting Harry's table gives us a **1-tile walk**! **Ted** wanders right next to the table at (53, 28)—three tiles closer than his spawn—so stepping south one tile to (52, 28) enters Poker in just **340 frames** (5.66 seconds) at **frame 27,901**.

Ted has **$3,000** (ante $30) against our $15,000. Using 16-beam global dynamic programming (**78 frames** of micro-delays), this TAS saves **117 frames** over greedy play and wins in **4,688 frames** (**78.00 seconds**)—the **fastest Draw Poker match in the entire TAS**. Ted falls at **frame 32,589** (bankroll **$18,000**), warping back to (49, 39).

**Opponent 8: Poker #4 — Lloyd (Frames 32,589 to 38,434; $18,000 to $30,000)**

Funded at $18,000 against **Lloyd**'s $12,000 stack (ante $100), this TAS walks **46 tiles** west and north from (49, 39) to (27, 35) in **1,092 frames** (18.17 seconds), entering Poker at **frame 33,681**.

Lloyd delivers the single biggest victory for global beam-search dynamic programming in the entire run. By looking ahead across all 10 hands with just **56 frames** of micro-delays, this TAS wins in **4,753 frames** (**79.09 seconds**). Lloyd falls at **frame 38,434** (bankroll **$30,000**), warping back to (49, 39).

**Opponent 9: Blackjack #4 — Stefany (Frames 38,434 to 43,689; $30,000 to $42,000)**

From (49, 39), this TAS walks **55 tiles** west (including a 4-tile detour around guests) to **Stefany** at (29, 42) in **989 frames** (16.46 seconds), entering at **frame 39,423**.

Starting here, all remaining Blackjack dealers (Blackjack #4 through #7) **refuse Surrender**. That does not slow us down: at **$12,000** with a $1,000 max bet (12-to-1 ratio), normal play still wins. Waiting **233 idle frames** in the greeting dialog snipes global **#1 seed $66** for **6 straight Double Downs** (+$2,000 each) in **4,266 frames** (**70.98 seconds**), finishing at **frame 43,689** with **$42,000**.

**Opponent 10: Poker #5 — Whitney (Frames 43,689 to 49,176; $42,000 to $60,000)**

Nearby in the southwest corner, **Whitney** takes a **15-tile** walk from (29, 42) to (18, 44) in **580 frames** (9.65 seconds), entering Poker at **frame 44,269**.

Whitney holds **$18,000** (ante $200). Global 16-beam dynamic programming invests **66 frames** of micro-delays to save **196 frames** over greedy play, winning the 9-fold + Hand 10 All-In match in **4,907 frames** (**81.65 seconds**). Whitney falls at **frame 49,176** (bankroll **$60,000**), warping back to (49, 39). Defeating Whitney *before* Blackjack #5 (Clyde) is a crucial route choice: without this $18,000 payout, we would have faced Clyde's $50,000 stack with only $42,000, unable to one-shot him on Hand 11.

**Opponent 11: Blackjack #5 — Clyde (Frames 49,176 to 54,189; $60,000 to $110,000)**

From (49, 39), this TAS walks **31 tiles** northwest (with a 2-tile detour) to **Clyde** at (42, 35) in **602 frames** (10.02 seconds), entering Blackjack at **frame 49,778**.

Clyde carries **$50,000** with a $1,000 max bet (50-to-1 ratio), making **10 minimum-bet burns + Hand 11 Select All-In** mandatory. Because Clyde refuses Surrender, this TAS burns 10 hands by betting $100 and immediately **Standing** (or landing Natural 21s). Since Standing forces the dealer to draw cards, the 33-card reshuffle triggers earlier—on **Hand 8** instead of Hand 9. Pausing **147 idle frames** in the greeting dialog and delaying **28 frames** at Hand 8's bet prompt re-seeds the second shoe for a clean Hand 11 All-In knockout, saving **114 frames**. Clyde falls in **4,411 frames** (**73.40 seconds**) at **frame 54,189**, lifting cash to **$110,000**.

**Opponent 12: Poker #6 — Jack (Frames 54,189 to 61,172; $110,000 to $180,000)**

Next comes a brilliant two-segment combo linking **Jack** directly into **Bo** (Blackjack #6). First, this TAS walks **27 tiles** (exact static minimum) from Clyde's table to intercept **Jack** at (54, 38) in **752 frames** (12.51 seconds), entering Poker at **frame 54,941**.

Jack holds **$70,000** (ante $500), comfortably funded at $110,000, yet his match takes **6,231 frames** (**103.68 seconds**)—over 20 seconds longer than earlier Poker matches. Exhaustive 256-seed testing revealed why: starting with Jack, high-tier Poker AI has **zero opponent auto-fold seeds (0 out of 256)**. Because the winner of each hand acts first on the next, folding Hand 1 hands the lead to Jack, who bets first on Hands 2 through 9 (~645 frames per hand) before you can fold. Even so, 9 folds + Hand 10 All-In beats three multi-raise hands by ~2,000 frames. Jack's match **intentionally spends 4 extra frames** (finishing at frame 61,172 instead of 61,168) to set up a 7-second breakthrough on the very next opponent. Jack falls at **frame 61,172** (bankroll **$180,000**), warping to (49, 39).

**Opponent 13: Blackjack #6 — Bo & The 17-Frame Wandering NPC Parity Flip (Frames 61,172 to 64,639; $180,000 to $250,000)**

From (49, 39), this TAS walks **58 tiles** north and west to **Bo** at (26, 20), arriving at frame 62,147, then waits just **5 frames** before pressing A to enter Blackjack at **frame 62,202** (total walk: **1,030 frames** / 17.14 seconds).

That 5-frame pause is one of the cleverest tricks in the entire run. Because Blackjack's greeting dialog steps in **2-frame increments**, entering on an even RNG seed traps you in the 64 even decks, while entering on an odd seed opens the 64 odd decks. Walking straight to Bo would have landed on an even seed, capping the best deck at 2,932 frames—while the **#1 fastest shoe of all 128** (**seed $15**, 1,928 frames of pure play) was locked behind *odd* parity!

How do you shift an even 16-frame overworld cycle by an *odd* number of frames? **By using a wandering casino guest as an odd clock!** Every wandering NPC's walking step takes **17 frames**—an *odd* number—and talking cannot start until that step finishes. Waiting for a patron to take a 17-frame step right as you press A shifts the talk boundary by an odd number of frames, flipping entry parity to **odd**! Normally, waiting for that NPC step cost 81 frames of standing still; paying 4 extra frames in Jack's match shifted the casino's NPC schedule so the parity flip happened after just **5 frames of waiting**!

Inside on odd parity, **157 idle frames** in the greeting dialog snipe **seed $15** for a blistering **5-hand** knockout of Bo's **$70,000** stack ($10,000 max bet): **Split-Double**, **Split-Double**, **Double**, **Double**, and **Stand** in **2,437 frames** (**40.55 seconds**)—saving over **7 seconds net**! Defeating Bo at **frame 64,639** completes a perfect **5-for-5 on global #1 128-seed shoes** across all normal Blackjack matches, lifting cash to **$250,000**.

**Opponent 14: Blackjack #7 — Bruno (Frames 64,639 to 69,515; $250,000 to $500,000)**

Walking **22 tiles** (exact static minimum) east and south from Bo's table reaches **Bruno**, the final Blackjack dealer, at (44, 24) in **461 frames** (7.67 seconds), entering at **frame 65,100**.

Bruno holds **$250,000** ($10,000 max bet, 25-to-1 ratio) and refuses Surrender, requiring one last **10-burn + Hand 11 Select All-In** match. Because our bankroll is *exactly* **$250,000**, the 10 burn hands ($1,000 min bet) cannot drop our cash below Bruno's before Hand 11. Sweeping all 64 reshuffling shoes, **205 idle frames** in Bruno's greeting dialog burn cleanly through 10 Stands and Natural 21s, trigger the mid-match reshuffle on **Hand 7**, and require **zero extra reshuffle delay** to deliver a **411-frame 1-shot Natural 21 All-In knockout** on Hand 11! Bruno falls in **4,415 frames** (**73.46 seconds**) at **frame 69,515**, doubling cash to **$500,000** and clearing all eight Blackjack dealers.

**Opponent 15: Poker #7 — Pam (Frames 69,515 to 76,315; $500,000 to $600,000)**

Exiting Bruno's table places us right beside **Pam**, who is standing directly on tile (45, 24). Instead of walking three tiles around her, this TAS waits an exact **17 frames** for her to step onto (46, 24), steps **1 tile** east onto (45, 24), and talks immediately—saving 15 frames and entering Poker at **frame 69,874** (**359 frames** / 5.97 seconds).

Pam holds **$100,000** (ante $1,000) and shares Jack's **0 out of 256** auto-fold AI. Global 16-beam dynamic programming needs just **28 frames** of total micro-delay across 10 hands to deliver the Hand 10 All-In win in **6,441 frames** (**107.17 seconds**). Pam falls at **frame 76,315** (bankroll **$600,000**), triggering the final free warp to (49, 39).

**Opponent 16: Poker #8 — Cindy (Frames 76,315 to 84,024; $600,000 to $1,000,000)**

The final casino-floor opponent, **Cindy**, requires the longest walk in the run: **57 tiles** from (49, 39) to (20, 27) in **1,238 frames** (20.60 seconds), using live space-time pathfinding to intercept her at (19, 27) and entering Poker at **frame 77,553**.

Cindy holds **$400,000** (ante $5,000, max bet $50,000). Exhaustive 256-seed sweeps proved she has **0 out of 256** auto-folds and **0 out of 256** $150,000+ multi-raise hands, confirming 9 folds + Hand 10 All-In is unbeatable. Using just **26 frames** of total delay via 16-beam dynamic programming, this TAS wins in **6,471 frames** (**107.67 seconds**) at **frame 84,024**. The bankroll hits exactly **$1,000,000**, all 16 defeat flags lock to "defeated," and **one frame later** (frame 84,025) the finale launches automatically.

**The Mansion Cutscene (Frames 84,024 to 85,613 — 26.44 seconds)**

Conquering all 16 opponents triggers the **Mansion lightning cutscene** introducing the **Casino King**. This **1,589-frame** sequence is 100% unskippable and ignores all input. Stress-testing across **61 out of 61 PPU dot-alignment shifts** (-30 to +30 dots) proved it identically enters the King's Poker table at **frame 85,613** on RNG seed **$D4**.

**Final Boss: The Casino King (Frames 85,613 to 98,569; $1,000,000 to $2,000,000)**

The **Casino King** ($1,000,000 bankroll, $10,000 ante, $100,000 max bet) breaks every rule we relied on earlier. His code **disables the Hand 10 Automatic All-In**, he has **0 out of 256** auto-folds, and his bet meter ticks in tiny **$1,000 steps**—meaning manually scrolling from $10,000 to $100,000 takes roughly **1,620 frames (27 full seconds)** on *every single betting round*!

To avoid wasting minutes scrolling the bet meter, this TAS combines **two extraordinary breakthroughs** to beat the King in **8 hands** and **12,956 frames** (**215.58 seconds**).

First is **Zero-Scroll "CALL_ONLY" Manipulation**. Whenever the *King* bets or raises, his wager appears instantly—no meter scrolling—and pressing **Call** matches it instantly with zero scrolling too. So this TAS manipulates the RNG so the *King* aggressively bets and raises into our winning hands while the player simply taps Call! Across **Hands 1 through 7**, seven consecutive zero-scroll wins drain **$130k, $130k, $130k, $120k, $120k, $130k, and $130k**—stripping away **$890,000** without ever scrolling the bet meter.

Second is a hidden loophole: the **Low-Stack Automatic All-In**. Even though the King's Hand 10 All-In is disabled, *Casino Kid* has a *second* All-In check the programmers left active: whenever an opponent's stack after paying the ante is less than or equal to the max bet, the game forces an automatic All-In! After seven zero-scroll wins, the King sits at **$110,000**. On **Hand 8**, paying the $10,000 ante drops him to **$100,000** (equal to the $100,000 max bet), triggering the **Low-Stack Auto All-In** and wiping out his final $110,000 in just **832 frames (13.84 seconds)** with a 6-frame delay! A **20-beam bucketed dynamic programming** search found the optimal delay sequence across all eight hands (40, 24, 44, 0, 32, 14, 38, and 6 frames—**198 frames** total).
