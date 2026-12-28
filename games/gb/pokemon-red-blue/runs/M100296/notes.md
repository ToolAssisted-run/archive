This run shaves 18 seconds off the previous glitchless TAS record of Pokémon Blue. The major time saves discovered are as follows: 

- The Cerulean rival fight now allows his Pidgeotto to knock our Wartortle into redbar at the start of the fight with three successive Quick Attacks, as opposed to waiting for his Bulbasaur to knock us into redbar at the end of the fight. Having redbar active earlier in the fight, while taking out his Abra and Rattata and Wartortle levels up to lv20, saves roughly 5 seconds in the run alone.

- We spend a few extra frames in the Mt Moon Super Nerd fight allowing his Koffing to hit Wartortle with Tackle for 3 HP. This keeps our starter consistently in redbar even after levelling up later, whereas before we had to recover this from a Peck from a Goldeen in a Cerulean gym trainer fight. On net, this saves around 1 second worth of frames.

- Sabrina is now fought after Erika and Blaine rather than before. This allows us to knock out her Alakazam with a Stomp crit instead of a Strength crit, which has a faster animation. This ordering change was found to save roughly 1 second overall.

- The final hiker fight in Rock Tunnel now lets all three of his team whiff a Selfdestruct instead of using Bubble to KO them, and in the same fight we accordingly whiff three Bites. Saves about 1 second.

- We no longer use a Rare Candy on our Tauros after Bruno, which was previously used in order to allow it to outspeed Agatha's Gengar. Instead, the Tauros we catch in the Safari Zone now has better stats/DVs (15 Attack, 15 Defense, 15 Speed) which allows it to speed-tie Gengar at level 44 and remove this extra step. To avoid an additional unnecessary level up as a consequence which would slow us down, Wartortle is now switched into Koga's Weezing as it misses a self-destruct, so that its EXP can be shared and reduce the amount Tauros gets. This new strategy costs about 5 seconds to execute but later saves about 7 seconds, shaving 2 seconds from the run overall.

- Various changes to our pokémon's movement ordering throughout the run, to hyper-optimize down the amount of frames spent scrolling up/down the move list during all required battles in the run. Examples include swapping our starter's Bubble and Water Gun in the move list during the Mt Moon Super Nerd fight, swapping Mega Punch and Tackle during the Route 25 Lass fight, forgetting Bubble instead of Tackle when learning Bite*, and swapping Tauros's Blizzard and Horn Drill during Bruno's fight. All of these combined end up saving roughly 3 seconds worth of frame saves throughout the run.

- Bag ordering optimization during Lavender Tower: during the ghost battle, we now shift the bicycle up to the top of the item list right before using the Poke Doll to escape the fight, so that all subsequent uses of the bike are faster. We also buy TM07 after buying the Poke Doll now in Celadon department store rather than before, so that it sits one slot higher in the bag and can be selected faster. Together, this saves about half a second.

- Some bugfixes and improvements in the search brute-force search algorithm (used to calculate the optimal route through caves without triggering an encounter, the most optimal combination of frames to execute moves in battle etc), which picks up roughly a further 3 and a half seconds of frame-level micro-optimizations from start to finish.

----

*When the game prints the names of battle moves on-screen, it does so under the hood by iterating over the list of all 165 moves that exist in the game until finding the matching {move ID, move name} pair for each move. Bubble is positioned far down this list (ID 145) whereas Tackle is near the top (ID 33). Due to this iterative lookup step, it takes roughly 1 frame longer for the game UI to render "Bubble" instead of "Tackle" in the battle menu. These single extra frames quickly add up when the run has to do this step for every player turn in every battle, so by forgetting Bubble early, we save around 80 frames on this alone.
