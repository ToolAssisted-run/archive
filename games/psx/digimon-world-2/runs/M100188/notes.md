# DW2 Any% TAS RUN by Glory_Seeker

## Technical information

### Game information

- Game: Digimon World 2 (USA)
- Platform: PlayStation (PSX)
- Region: NTSC-U
- Disc serial: SLUS-01193
- Game hash (BizHawk): 9490AFF1
- Full disc CRC32: B0CD9681

### Emulation settings

- Emulator: BizHawk 2.11.1
- Core: Nymashock
- BIOS: PSX_3.0(A).bin (Version 3.0, 1996-11-18)
- BIOS SHA-1: 0555C6FAE8906F3F09BAF5988F00E55F88E9F30B
- Sync settings: Default Mednafen settings
- Controller: Standard gamepad (Port 1)
- Does not start from a savestate

### Run information

- Category: Any%
- Rerecord count: 302373
- Timing method: RTA
- Start frame: 1663 (New Game selection)
- End frame: 2145183 (Win screen after defeating GAIA 2)
- RTA frame count: 2143520
- Final RTA time: 9:56:01.058

The RTA time was measured using LiveSplit during movie playback in BizHawk. A Lua script was used to automatically start and stop the timer at the specified frames, following the RTA timing boundaries. The movie includes one additional input after the timing endpoint to clear the results screen and show the credits.


## How does this run improve on the previous one?

My previous run was my first TAS ever and, until now, the only Any% DW2 TAS. It was not intended to be the fastest possible run, but rather to see how much faster the game could be beaten compared to a normal playthrough. With that in mind, I went for favorable RNG outcomes that were quick to obtain and fast inputs, but not necessarily optimal ones. This time, however, the run is much more precise in its RNG choices. The use of Lua scripts enabled me to optimize the two main RNG-dependent aspects of the run: battles and layouts.

Is this the absolute fastest run possible? Probably not. But that has less to do with the inputs themselves than with the overall route choice. DW2 routing offers such a wide variety of possibilities that it is really hard to compare one route to another without doing a full run. This route is different from my previous one, but the general strategy still needs to be more or less the same.

## General strategy

By far the biggest time saves in a TAS of this game come from manipulating battle RNG and domain layouts. According to my testing, the RNG in both cases changes every 2 frames, so we can get different results just by waiting a little before making the input. Here’s a quick summary of how these mechanics work and how I optimized them.

### Battle manipulation

It is important to note that damage in battle is deterministic rather than being drawn from a range of values. Under the same conditions, two attacks will do exactly the same amount of damage. There are also no critical hits. So there is no way to use RNG manipulation to make us hit harder. The time saved in battles (aside from having different Digimon as a result of overall routing) comes from skipping attack animations.

Every time a Digimon attacks, it plays a really slow animation for its tech. I estimate that a single-target attack usually takes between 680 and 710 frames to finish and advance to the next Digimon in the queue. However, if the enemy misses, the animation is cut down to about 194 frames. That’s more than 8 seconds saved every time an opponent misses. Even better, if an enemy is KO’d before its turn, it only takes around 4 frames for the game to process what would have been its turn, bringing the time saved to more than 11 seconds. The savings can be even greater with AoE attacks that have longer animations. So, to get the fastest fight, we want enemies to either miss on their turns or get KO’d before they can act.

The chance of an attack missing is based on the SPD stats of both the attacker and the defender. If both have the same speed, the chance of the attacker missing is around 5%. Considering that we usually fight 3 enemies, the chance of all of them missing in a single turn is only 0.0125%. We would still need to account for our own Digimon having to hit on that same turn. Even if we’re twice as fast as the enemy, the chance only goes up to about 0.1%. Theoretically, we could search for that perfect RNG seed, but the odds are not in our favor, and by the time we find it, we likely won’t be saving any time at all.

To solve this, we use paralysis. Paralysis makes enemies much more likely to miss, regardless of the difference in speed. So we want to get attacks that inflict paralysis as soon as possible and keep the enemies paralyzed throughout the fight. That makes searching for the fastest RNG much more reliable.

It is important to note that the fastest RNG is not always the perfect RNG. The perfect RNG, although statistically attainable, might take so long to manipulate that it ends up not saving any time. The very first fight of the run illustrates this. The best possible outcome would be for Lilymon and Triceramon to attack before Veedramon for a dead skip, while Leomon and ToyAgumon both miss. In my testing, given the time I took to get to the fight and all the other RNG changes along the way, going for the perfect RNG would actually have been slower because the wait would have taken longer than watching one enemy attack animation. Another example is when I actually want enemies to attack because they are confused. The turn in which they attack is slower, but it can shorten the battle as a whole, which is what we want.

### Battle commands

We can manipulate turn RNG to get the outcome we want on a given turn, but which attacks should I use, and who should I target? To answer that, I also created a tool to help analyze battles in a speedrun (TAS or not). The tool is available at <https://dw2speedrunplanner.lovable.app/> and basically tests all the options available to your team, taking into account the stats and moves of both sides to find the fastest way to end the fight. I tried to replicate the game’s battle engine as closely as possible and estimated the frame cost of every action, including the time spent entering commands between rounds. That way, I can determine the best way to approach a fight, at least in theory. The tool also allows you to import and export runs. If you want a more detailed breakdown of this TAS, you can [download the complete route file](https://github.com/glory-seeker-hub/DW2-TAS/releases/download/any-percent-2026/dw2-speedrunplanner-run-TAS-2026-11-29.json) and import it into the DW2 Speedrun Planner to see all the events in the run. Keep in mind that the stats shown in the Run Planner are the average stats you would get by following that route, not the actual stats I had during the TAS.

### Stat gain manipulation

As mentioned before, this game does not have critical hits, but there is another way to increase our damage output considerably: manipulating stat gains on level-up. I didn’t do this right from the start, but I started before the point where I thought it would matter most. Since the result of a DNA Digivolution only inherits a fraction of its parents’ stats, the effect of the parents’ stat gains is diminished in the resulting Digimon. However, after DNA Digivolution, we get the full benefit of subsequent stat gains, and that does show up in the long run. There is an issue, though.

Stat gains on level-up are calculated on the frame when the results screen (the one showing the EXP and Bits gained from the fight) appears, before any input is made on that screen. That means the input that controls stat gains is the last command given on the final turn of the fight, which also controls turn RNG (turn order, misses…), so a single input controls A LOT of variables. This makes the final turn especially challenging to optimize because the frame that gives perfect stat gains might produce a bad turn, and vice versa. It also raises a really hard question: how many frames can we afford to wait for the desired outcome while still saving time overall? With battle manipulation, we have a clear upper limit. It only makes sense to wait for an enemy to miss if the wait is shorter than the time saved by skipping the attack animation. Here, however, we don’t have such a benchmark. One extra point in ATK might let us clutch a dead skip in a boss fight 5 domains later, and we have no way of knowing that at the time of the level-up.

With that in mind, I limited stat gain manipulation to ATK and SPD, since the other stats basically don’t matter in a TAS. Even with this restriction, it is hard to get perfect stat gains, especially when more than one Digimon levels up at once. And by hard, I mean that the desired outcome might not show up even after 1,000 frames of waiting. So, to avoid waiting too long, we still need to give up 1 or 2 points in stat gains. I actually tried to use these less-than-perfect gains to control the relative SPD of my final team, making it more likely that the Duo Scissor Claw and/or Stun Ray/RottenRainballs users would act before my main damage dealer. That means I almost always went for perfect ATK gains and slightly suboptimal SPD gains, distributed accordingly. As for how long I should wait, I still don’t have a clear answer. I basically checked a lot of possible outcomes (final turn + stat gains) and picked one that seemed good enough, but I can’t be certain whether I gained or lost time by doing this.

### Domain manipulation

Domain manipulation works in a similar way. The floor layout is determined by the RNG on the frame when you enter the portal, so you just need to wait 2 frames to see a different layout. As expected, the goal in most cases is to get to the portal as fast as possible. To do that, we search for the layout with the fewest steps between the spawn point and the portal, while also minimizing enemy movement, since it costs time even when it doesn’t trigger a fight. However, in some cases, the objective is to reach a specific encounter to farm EXP or catch a Digimon. The search depends on whether we will keep going or use Autopilot right afterward. If we want to keep going, we also need the portal to be close. If we want to bail out afterward, we only need to worry about reaching the encounter itself.

## Run overview

### Boot Domain

- Defeat Leomon
  - The best scenario is for Veedramon to get KO’d before his turn and for Leomon and ToyAgumon to miss, but during the search I couldn’t find an RNG outcome that met all those conditions AND still saved time (I could search for longer, but it isn’t worth waiting longer than the time a miss would actually save).

### City

- Start Virus
  - Virus has the best DNA lines and high attack gain while also providing the earliest form of paralysis possible;
  - We don’t really care about HP since we won’t be taking too much damage, just on the turn(s) before applying paralysis so the bad HP gain is not a problem.
- Shop
  - Sell all items;
  - Buy 3 Skateboards.
    - We actually need 4 for the early catches but we also want to upgrade EP. However, we don’t need to upgrade this early so it should be faster to buy 4 here at once and upgrade later.
- Gate
  - Upgrade EP once.
    - We can beat BIOS with 100 EP and then go directly to the next battery so maybe this could be skipped.

### SCSI Domain

- 2F
  - Catch a Betamon close to the portal.
    - Betamon gives access to the best Champion AoE;
    - Its stats are not good but we can mitigate that with DNA.
- 3F
  - We want 2 fights and a nearby portal so Betamon can get to Lv 2 before the boss.
- Defeat Hagurumon
- Leave through the portal
  - In most cases, it is actually faster than going for Autopilot.

### Disk Domain

- 2F
  - Catch Gazimon;
    - No need to be close to the portal since we want to Autopilot right afterward.
  - Do 1 extra fight to get Gazimon to Lv 2.
- We need the extra level and a Gazimon to actually win the next fights.

### Boot Domain

- Catch two Gazimon
  - Need to buy another Skateboard;
  - Hardest fight in the game;
  - They are much faster than us, so it is very unlikely that they will miss without paralysis;
  - This Gazimon has really good stats, so I think it is worth the time spent catching it.

### Video Domain

- Defeat Kokatorimon

### Disk Domain

- 3F
  - It is faster to go around the acid because of the damage animation.
- Defeat Numemon
  - We’re way faster than we would normally be here, so we can get some misses without paralysis;
  - Since a dead skip is faster than a miss, we focus on the enemies on the sides while forcing the others to miss.
- Talk to Angemon
- Autopilot
  - This is one instance where it is better to Autopilot.

### City and Meditation Dome

- Get the free extra Toy Plane
- Get money from Angemon
  - Manip RNG before leaving the room so that Bertran isn’t in the way.

### BIOS Domain

- Skip MetalGreymon
- Defeat Centarumon
  - On turn 1, we KO Gabumon and get some misses from the others;
  - On turn 2, we paralyze both and leave Starmon at low HP;
  - On turn 3, we finish off Starmon (an actual dead skip) and control Centarumon until the end.

### City

- Buy 4 D Gifts and 2 E Gifts
  - Woodmon and Numemon catches.

### Web Domain

- 5F
  - Catch Woodmon.
- Fight 2 more Woodmon to get all to Lv 10
  - One is already found on the boss floor so we only need one extra on 6F.
- Defeat Kuwagamon

### City

- Buy Turtle Bat and Missile Gun
- Buy 3 Mag Missile 1 and 1 Drill Missile 1
  - Mandatory Spore + Shortcut on Drive.

### Drive Domain

- 1F
  - Do one fight to learn Champion techs.
- Defeat Birdramon

### City and Meditation Dome

- Switch D-Tyrannomon with Woodmon
  - D-Tyrannomon is already capped and Woodmon can level up to get some stats.

### Modem Domain

- Defeat Greymon
  - Greymon is harder to manip because of Slamming Tusk, which doubles his speed for the turn, so it is better to paralyze the enemies on the sides first and then search for favorable RNG to paralyze him on the second turn.
    - Being able to paralyze him and make him miss on the same turn depends on him not using Slamming Tusk. If we combine that with the requirement to paralyze another Digimon, finding a favorable seed becomes harder and takes longer.
  - Funnily enough, Greymon missed without paralysis on a couple of turns. I did wait for a frame that would guarantee paralysis because it could save frames on later turns, but that turned out not to be the case.
- Defeat Kim

### Device Dome and City

- Coliseum fights
- Free up a slot in the Digi-Beetle for a catch

### Disk Domain 2

- 2F
  - Catch Numemon and leave.

### City

- Trade Numemon for Megadramon
- DNA
  - Woodmon + Nanimon;
    - This will give us RottenRainballs, a good source of poison.
  - D-Tyrannomon + Nanimon.
    - This will mitigate the problem with D-Tyrannomon stats.

### Device Dome

- Buy
  - 6 Digivice and 1 Card Game (Data);
    - 2 Digivices and 1 Card Game for Yanmamon catch;
    - 3 Digivices for Tankmon catch;
    - 1 Digivice for Clockmon during the story.
  - 1 Skateboard and 1 Kickboard (Virus);
    - Syakomon catch.
  - 3 Vir-Mp-Rom;
  - 3 Mag Missiles 2.
    - 1 for Disk 2;
    - 1 for Video 2;
    - 1 for Web 2.
- Buying ammo first and then buying items makes you teleport 2 tiles away when leaving.
- Remove Junk parts and Toy Planes and transfer:
  - 2 Digivice;
  - 1 Card Game;
  - 1 Skateboard;
  - 1 Kickboard;
  - 2 Mags;
  - 1 Vir-Mp-Rom;

### SCSI Domain 2

- Farm until both Rookies reach Lv 10
  - Megadramon can exactly one shot Drimogemon and Palmon.
- 5F
  - Catch Yanmamon.
- Don’t use Yanmamon on the boss
  - The extra EXP on Megadramon will make him reach Lv 25 by the time we DNA.
- Manip a memory bug on boss floor because it only triggers one text box.
- Defeat Bakemon
  - Bakemon can guard, which is around 59 frames faster than a miss, so we want him to guard if we’re not hitting him;
  - On turn 4, we hit him while he is guarding because the damage reduction does not make us need an extra attack, so it is faster to hit through the guard.

### City

- Digivolve
  - I didn’t test this, but it looks like it is faster to Digivolve at the base rather than at Device Dome, even with the additional guard dialogue.
    - At Device Dome, it takes much longer to walk to the lab and back out.
- Transfer Megadramon

### Disk Domain 2

- 1F
  - Catch Syakomon.
    - Also level up to 12;
    - We can use guard manip again on Syakomon to speed up the fight.
- Defeat Bertran
  - The first time we need to choose between poison and paralysis;
  - Going for paralysis first is usually better, especially considering that Bertran’s Vegiemon can lifesteal.
- Defeat Damien
  - Damien’s fight is really hard to optimize, especially turn 1;
    - The ideal turn 1 would look like this:
      - RedVegiemon before Bakemon (RottenRainballs on Bakemon);
    - Bakemon keeps Poison power (AoE poison);
    - Yanmamon after Bakemon (to make use of the poison right away);
    - P-Sukamon uses Panic Wave (faster than attacking), but the target either loses confusion or misses;
    - Ideally, someone misses.
  - Getting all of these conditions at once is unlikely, so we have to give up on something.

### Video Domain 2

- 4F
  - Catch Ikkakumon.
    - First use of confusion to speed up the battle.
- Manip memory bug on boss floor again
- Defeat Devimon
  - Another annoying fight to optimize, since they can inflict paralysis and confusion with counters.

### BIOS Domain 2

- 5F
  - Catch SandYanmamon;
  - From now on, the basic strategy is to use Stun Ray + Fire Blast to spread paralysis on turn 1 and then maintain it throughout the fight.
- Defeat Tankmon
  - Clockmon makes it hard to paralyze everyone on turn 1. He must either target Megadramon or miss.

### Web Domain 2

- 9F
  - Catch Tankmon.
- Defeat SkullGreymon
  - These guys are considerably faster than us, so on turn 1 it is hard to paralyze them before they act, and on turn 4 it is also hard to dead skip both Devidramon and D-Tyrannomon.

### Drive Domain 2

- Defeat Garudamon
  - They are also faster than us, so on turn 1 we are unlikely to paralyze them before they attack, and we have to rely on a natural miss.
  - This is the first fight where I used additional manip to get the best stat gains on level-up.

### City and Meditation Dome

- Buy Pegasus Engine and upgrade beetle
  - Pegasus allows us to use higher-level parts later on and also helps us survive the acid on the Soft Domain boss floor.

### Modem Domain 2

- Defeat Joy Joy
  - Another fight with a possible guard;
  - Monzaemon has 2 possible assists, so he is unlikely to miss.
- 10F
  - Going around the acid is slightly faster.
- Defeat Bertran
  - Tankmon actually helps us here, and Digitamamon mostly uses assists, so AoE paralysis is not worth it;
  - Megadramon can nullify Mega Heal, so we can quickly finish off Deramon;
  - Longer delay on the final turn to get maximum stat gain on level-up.
- Defeat MetalMamemon

### DVD Domain

- Defeat Ben

### Code Domain

- 5F
  - Catch N-Drimogemon;
  - Confusion on N-Drimogemon acts like a skip on every turn when he doesn’t heal, so it is even better than paralysis.
- Defeat Damien
  - These guys have 10 more SPD than Bakemon, so we won’t be able to paralyze them before they attack and have to rely on natural misses on turn 1;
    - Bakemon reached his level cap before I started manipulating stat gains, so he is considerably slower than he could have been. It turns out that he was actually slower than average.
  - Making Cherrymon miss is faster, but Etemon can block our attacks with motivation down, so we need to focus on him on turn 1.

### City

- Trade N-Drimogemon for MetalMamemon
- DNA
  - Bakemon + MetalMamemon;
    - This will give us a Myotismon with Grisly Wing and Fire Blast II so he has AoE and single-target Ultimate attack;
    - He also gets Fire Blast to help with leveling up from Champion to Ultimate;
    - This is the main damage dealer.
  - Megadramon + Yanmamon;
    - This gives us a dedicated, fast Duo Scissor Claw user;
    - Also has Darkside Attack as a strong single-target attack.
  - RedVegiemon + SandYanmamon.
    - This gives us a second support Okuwamon that has Stun Ray and RottenRainballs in addition to Duo Scissor Claw.
- This is the final team
  - We want to get to Lv 22 as soon as possible, so we will be fighting wild encounters along the way to the bosses.

### BIOS Domain

- Farm to Lv 11
- BIOS is ideal because it has mostly Data encounters and we have 3 Virus Digimon

### Device Dome

- Digivolve and buy items
  - 1 Mag Missile 3 for Laser Domain;
  - MP-ROMs.
- Buy the ROMs on the way back to teleport 2 tiles again

### Laser Domain

- We want to get to Lv 21 by the end of this domain
- There are 3 boss battles and 3 Piximon in our way on 11F which already give a good amount of EXP so we just need to plan the wild encounters accordingly
- Since this is a mixed domain, we focus on Virus or Data fights and avoid Vaccine encounters, except for Angemon on 1F to learn Champion attacks.
- In some battles, confusion works much better than paralysis because it can cause some enemies to skip their turn entirely.
- 9F
  - Manip to get a Drill Missile 3 to use on 11F.
- 11F
  - Manip to get a Max Driver on chest;
  - Break the shortcut with the Drill 3;
  - The Piximon fights can be done in two turns, but that requires Icemon to stay confused and hit Togemon on turn 1, which makes the optimal outcome harder to get.
- Defeat Damien
  - AoE paralysis is nice, but Scissor Claw ends up being more valuable than Stun Ray because RedVegiemon spams assists that are immune to paralysis.
- Defeat Crimson
  - Pretty long fight so AoE paralysis and poison works nicely here. This time we don’t have a Vaccine Digimon on our team so S-Mammothmon won’t use Hyper Flashing.
- Defeat Blood Knight

### Power Domain

- 2F
  - There are 4 mandatory Tyrannomon encounters that are very quick to deal with and give us enough EXP to reach Lv 22 after defeating M-Tyrannomon.
- Defeat M-Tyrannomon
- After this, we are on absolute go mode: no more wild encounters for the rest of the run

### File City

- Buy
  - Stork box;
    - So we don’t have to worry about item slots;
    - We want to carry some healing for Data Domain and some Mags too.
  - Purple tire;
    - To be able to go through Soft Domain boss floor.
  - Laser Hand
    - To increase the odds of opening chests safely.
  - 6 Mags.
    - 1 for Scan Domain;
    - 1 for Port Domain;
    - 2 for Diode Domain;
    - 1 for Mega Domain;
    - 1 for Patch.

### Scan Domain

- We start on Scan Domain because it can give us Power Chips to increase our DPS
- It is also convenient that the boss fight features Data/Virus Digimon and gives us another level-up, so we can fight the less favorable bosses when we’re stronger.
- 12F
  - Manip the layout to get as many Power Chips as possible;
    - Also manip the chest-opening timing to get favorable trap outcomes.
  - Use them all on Myotismon, our main damage dealer;
  - Manip chip usage to get the maximum stat gains from them.
- 14F
  - Going left is faster even though it is a longer path, because there is one fewer fight to run away from.
- Defeat Pumpkinmon

### Port Domain

- Another Data boss
- Defeat SkullMeramon

### Diode Domain

- Virus boss
- Use 2 Mags for shortcut on the boss floor
  - This was the first time I actually checked whether it would be faster to reveal the spore by bumping into it, but it wasn’t.
- Defeat Phantomon

### Giga Domain

- Leave the Vaccine boss for last
- Manip 1F so no bugs spawn on the mandatory path
- Manip 13F so no bugs spawn on the mandatory path
- Defeat Zudomon
  - The extra damage from poison actually matters here if we want to finish in 3 turns.

### Patch Domain

- Start with Patch Domain to get Speed Chips early.
- 14F
  - Manip to get 3 Speed Chips and use them;
    - 2 on the first Okuwamon and 1 on Myotismon;
    - The second Okuwamon is already faster and can still level up;
    - With these chips, both Okuwamon will be faster than Myotismon, but all three will have good speed.
- 15F
  - Manip to get a Power Chip from the boss chest.
  - We can use one Mag to avoid the two wild encounters in the middle room.
- Defeat C-WarGreymon
  - We are as fast as Triceramon, so there is a reasonable chance of acting before he uses Invincibility;
  - We take advantage of that to inflict paralysis and deal damage to C-WarGreymon every turn;
  - Use Stun Ray on the second Okuwamon instead of Myotismon;
    - Scorpiomon has a counter, so we want to paralyze him on the first hit.
- Get the Power Chip after the boss and use it on Myotismon
  - Since we already have the menu open, it is faster to use Autopilot in this instance.

### Data Domain

- Go to Data Domain next so the second Okuwamon can gain all its remaining levels as soon as possible.
- 8F
  - Defeat Bertran;
  - Defeat Joy Joy.
    - Guard on turn 3 so Myotismon has enough MP to use Grisly Wing 3 times in the next fight.
- 11F
  - Defeat Mark Schultz;
  - Use Max Driver to refill MPs;
  - Defeat Debbie;
    - On turn 2, we interrupt with the second Okuwamon because both Okuwamon are faster than Myotismon, but one Duo Scissor Claw + Grisly Wing is enough to finish the fight;
    - With the interrupt, we make sure to bypass the second Okuwamon’s turn entirely.
  - Defeat Chris Conner.
- Defeat Gekomon
- Going up on the room after Gekomon is 1 tile faster
- Defeat C-Pierrotmon
  - We use Fire Blast II with Myotismon on turn 1 because we need to hit Andromon with Grisly Wing after two DEF reductions, or he won’t go down on turn 3;
  - This means that the Stun Ray must target the second Okuwamon instead;
  - C-Pierrotmon is very fast and I wasn’t able to find the right RNG to make all of them miss on turn 1.

### Mega Domain

- Defeat C-Seadramon

### File City

- Buy 3 MechFix-EX
  - In my tests, the minimum number of red acid tiles on Soft Domain 16F was 11, which means we need more HP to get through;
  - With 2,000 HP, 3 MechFix-EX is the maximum we can use while still getting their full healing value, and we don’t want to open the menu more than once to heal.

### Soft Domain

- Defeat Crimson
  - On turn 3, Myotismon can finish the fight by himself, so we go for an interrupt with the second Okuwamon to remove him from the queue again.
- Manip 16F for up to 12 red acids
- Defeat ChaosLord
  - Since there is only one enemy, we can use E-Stun Blast instead of Stun Ray.

### Device Dome

- Buy
  - 3 Mag Missiles 5 and 3 Drill Missiles 5
    - There are actually 4 mandatory spores in the remaining domains, but I only realized that too late. We fix that by getting an extra Mag from a chest later, which is faster than buying another one;
    - The drills can save time on shortcuts on some layouts.
  - 10 MechFix-EX
    - There are still red acid tiles along the way that can’t be completely avoided, so we need to make sure we can get through them;
    - Technically, we could have bought these before Soft Domain, which would have been slightly faster.

### RAM Domain

- 7F
  - Defeat Pierrotmon
    - This fight can be done in two turns, but it requires both Okuwamon to attack on turn 1 for maximum damage;
      - That means we don’t inflict paralysis, so it only saves time if at least Machinedramon misses; otherwise, he will waste too much time attacking.
      - Luckily, there was an RNG seed that made all 3 miss without paralysis, so this strat is faster than going for Stun Ray.
- 12F
  - Manip the mines timing to get favorable outcomes;
  - Defeat Boltmon;
    - On turn 3, we only need Myotismon’s attack to finish the fight, so we use the interrupt trick with the second Okuwamon once more.
  - Use MP-ROM on Myotismon.
- 17F
  - Manip for no red acid;
    - It requires a long delay, but it is still faster than using an item.
  - Manip the mines timing to get favorable outcomes;
  - Defeat Damien.
    - One more instance where using an interrupt with the second Okuwamon helps on the final turn.

### ROM Domain

- Manip a chest with a Mag Missile 5 on 1F to have enough Mags to beat the game without extra shopping.
- Defeat Crimson
  - Here, we take advantage of NeoCrimson’s unique attack: Blind Attack;
  - This tech hits hard, but the target is chosen randomly and can even be NeoCrimson himself;
  - This means that he can actually help us finish faster, so we don’t want him to miss.

### City

- Time for the Coliseum gauntlet
- Most fights are the usual double DSC + Grisly Wing strat
- Rank 7-B
  - This is the first fight that can’t be done in one turn, but only Angewomon survives, so we don’t need to go for paralysis;
  - They can all guard as well, so we manip for Angewomon to guard, since the damage reduction won’t stop us from taking her down in one hit on turn 2.
- Rank 7-C
  - In this one, they all survive the first turn, so it is better to stop them on turn 1 while dealing some damage and then finish the fight on turn 2;
  - Confusion on Phantomon acts like a complete skip again, which is faster than a miss;
    - Fun fact: In my testing, I noticed that the game still registers the turn even when it is skipped. There were RNG outcomes where Phantomon didn’t attack but recovered from paralysis anyway.
  - On turn 2, we just need the second Okuwamon and Myotismon to attack to finish the fight.
- Rank 8-A
  - We use the interrupt tech again on turn 2 to speed up the search.
- Rank 8-B
  - On turn 2, we need the second Okuwamon and Myotismon to hit to finish the fight, so we manip to make the first Okuwamon go last.
- Rank 8-C
  - Zudokorn has no chance here;
  - After this, we get a Power Chip, but the 3 extra points of ATK won’t save enough time in the remaining fights to make up for the time spent using it;
    - We could potentially save around 500 frames in the GAIA 1 fight, but using the chip takes more time than that;
    - In the previous instance, we used only one chip, but at least we used Autopilot right afterward, which saved a little time
- Rank 9-A
  - Usual strat on turn 1, followed by the interrupt strat on turn 2.
- Rank 9-B
  - Counters make it hard to dead skip, so on turn 1 we manip for MetalMamemon to use assist, which allows us to dead skip MetalMamemon;
  - On turn 2, we guard with the first Okuwamon so he doesn’t trigger a counter, and then the other two can finish the fight.
- Rank 9-C
  - They have the highest stats in the Coliseum and are also Vaccine Digimon, so we don’t have enough damage to finish the fight on turn 1 (if we go all-out on offense) or turn 2 (if we use the basic Stun Ray strat).
  - We can finish in two turns with the help of a confused Magnadramon, but we need to give up on paralysis and just hope the other two miss.
  - On turn 2, we interrupt with the second Okuwamon and attack with the others to finish the fight with Magnadramon’s help again.

### Core Tower

- Defeat Virus Guardian
  - A long fight, but pretty standard. Since there is only one enemy, we don’t need Stun Ray and can go for E-Stun Blast instead;
  - Poison applied on turn 1 adds enough damage over time to let us finish the fight on turn 5;
  - On turn 5, we manip for no counter to get a true dead skip.

### Chaos Tower

- Defeat GAIA 1
  - To finish the fight with just one hit on turn 3, we need to go all-out on damage on turn 1, so we search for a natural miss;
  - On turn 2, we can go for paralysis with the first Okuwamon to get a faster miss;
  - On turn 3, Myotismon can finish the fight in one hit, so we go for the interrupt strat once more.
- Defeat GAIA 2
  - The hands are faster than us, so we won’t be getting misses caused by paralysis on turn 1;
  - We have to wait a long time because we want not only a natural miss but also to avoid the left hand’s assist, since we need full damage to finish off the hands on turn 2;
  - We can never dead skip the hands on turn 2 because their SPD is 11 points higher than Myotismon’s, so he can’t act before them;
    - But without the ATK reduction, we can finish them off on turn 2.
  - On turn 5, the second Okuwamon can finish the fight in one hit and is the fastest on the field, so we just select Duo Scissor Claw with the first Okuwamon and Grisly Wing with Myotismon to save frames on tech selection.
  - Myotismon can also finish in one hit but the second Okuwamon has a much higher chance of going first so we don’t need to select Fire Blast II.
- Timing ends on the Win screen after beating GAIA 2
  - The TAS makes one more input to clear the results screen and show the credits.
  - Run started on frame 1663 (Select New Game) and ended on frame 2145183 (Win screen on GAIA 2).

## What could be improved?

- I tried hard to maximize speed in this run, but not everything went as well as it could have, mainly because there is a considerable time gap between when a decision is made and when it pays off.
- Here’s what I think can be improved:
  - Earlier stat gain manipulation;
    - I started manipulating stat gains mid-run. It is very hard to say how much starting earlier would help, because you lose frames every time you manip and can’t say for certain how much time that specific gain will save later;
    - In any case, controlling stat gains from the get-go lets you weigh your options instead of just trusting that you’re going to have enough;
    - For instance, my Bakemon had lower-than-average speed, which made some dead skips almost impossible to achieve. Higher SPD gains on him could save a decent number of frames along the way.
  - Autopilot vs. exit portal;
    - I didn’t test whether it was faster to go to the portal or use Autopilot in every domain;
    - I mostly went for exit portals, but maybe they aren’t the fastest option as often as I think.
  - MechFix-EX vs. Wyvern Engine;
    - Before Soft Domain, we’re faced with a choice: we can upgrade the engine to get 3,000 HP or buy MechFix-EX;
    - Buying the engine costs more frames upfront because you have to install it, but it can save time by reducing item usage later on;
    - The engine route is also safer for RAM Domain later on, which is something I hadn’t considered at the time.
  - Better shopping/item management;
    - Upgraded the Bat at the start, but it wasn’t necessary;
    - Bought MP-ROMs that weren’t used;
    - Bought Drills that weren’t used;
    - Bought MechFix items on two separate occasions, and the second purchase wasn’t even necessary;
    - Had to get a Mag Missile 5 from a chest because I hadn’t bought enough.
  - General routing.
    - This is the big one. The choices about what to catch, which Digimon to DNA, and when to do so drastically change the outcome of the run;
    - I followed a specific route to get what I consider a strong final team, but that is not the only possible team;
    - I could have DNA’d Megadramon and Yanmamon earlier, for instance, but I would lose the extra levels on the resulting Digimon’s level cap.
- All of these, with the exception of overall routing, are very minor changes that would save frames on the actions themselves, but there is no way to know how they would affect later battles. Maybe we would need to wait longer in a later battle to get favorable RNG, or maybe we could wait less and save even more frames.
