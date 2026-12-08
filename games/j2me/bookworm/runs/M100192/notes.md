# Submission comments
Bookworm is a word puzzle where the infamous worm Lex is fed by spelling words on a staggered board. Used letters disappear, the surviving tiles fall, and new letters fill the gaps at the top. The goal of this TAS is to reach the highest rank, *”Bookworm Supreme”*, in Classic mode.
# Game mechanics
### Timing
The game aims for one update every 66 ms, which is a framerate of ~15.15 FPS. Hence, at 60 FPS this leads to an update every 4 (or sometimes 3) frames.
### Levels and ranks
Each level requires `1,000 * (level + 1)` points of progress, so the *total points* needed to complete level `L` are `500 * L * (L + 3)`. Importantly, any excess points count toward the next level. Note that while there are only 36 rank names, the [level counter can keep going indefinitely](https://i.postimg.cc/1zwK5t6D/max-rank-proof.png).
### Spelling words
A word uses three to eight different tiles (each letter is a tile, with the exception of “Qu” which is a single tile and takes one key press). Each tile must touch the next one along one of the six directions of the staggered grid. The game's English dictionary contains 61,223 distinct entries, attached to this submission as `bookworm-words.zip` (just open the .sav file inside with a standard text editor).
The first level can only be played by moving the cursor. In level 2, the “single-tap mode” becomes available, where a word can be entered using the number keys:
| Key | Letters |
| --- | --- |
| 2 | ABC |
| 3 | DEF |
| 4 | GHI |
| 5 | JKL |
| 6 | MNO |
| 7 | PQRS |
| 8 | TUV |
| 9 | WXYZ |

For example, “SLEIGHS” can be entered by pressing the numbers `7534447` (S=7, L=5, etc.). If the entered word is on the board, the game will select it automatically. If multiple words on the board fit the entered numbers, then available candidates can be cycled with `*` and `#` before submitting the word.
There is also a Scramble softkey which refreshes the board when the selection is empty; however, this is irrelevant for this TAS because we never encounter this situation.
### Scoring
Words are scored via this formula:
```text
Points = 10 * (level + sum of letter values)
            * (tiles played + sum of gem weights)
         + bonus-word points
```
The individual terms function as follows:
##### Letter values
| Letter value | Tiles |
| ---: | --- |
| 1 | A, E, I, O, S |
| 2 | L, N, R, T, U |
| 3 | D, G |
| 4 | B, C, M, P |
| 5 | F, H, V |
| 6 | W, Y |
| 7 | K, Qu |
| 8 | J, * |
| 10 | Z |

##### Gem weights
Tiles can get a color -- called “gem” -- which is a mechanic that becomes available in level 2. The length of a play determines which gem the game tries to place.
| Tiles in the word | Gem | Added length value |
| ---: | --- | ---: |
| 5 | Green | 2 |
| 6 | Gold | 4 |
| 7 | Sapphire | 7 |
| 8 | Diamond | 10 |

(Note that the sapphire and diamond tutorials say +6 and +8, but the actual score calculation uses +7 and +10).

Moreover, a play can also earn a second gem by using a combination of gems (even a three- or four-tile word can do this):
| Gems used in one word | Additional gem |
| --- | --- |
| Two gold and a sapphire, or two sapphires | Diamond |
| Two green and a gold, or two gold | Sapphire |
| Green and gold, or two green | Gold |
| Green and sapphire, or gold and sapphire | Sapphire |
| Diamond and any another gem | Diamond |

##### Bonus words
This mechanic first appears in level 3: the game presents a word at the bottom of the screen which, when played, awards bonus points. The first time this bonus is 1,000 points, the second time it’s 2,000, and bonus `n` adds `1,000 * n`. The bonus word is length three for bonuses 1-4, four for bonuses 5-9, and five from bonus word 10 onward. Also, importantly, the next target is chosen on the frame the current bonus word is submitted. 
### Burning tiles
Burning tiles have two functions: if neither that tile nor the tile above it are part of a submitted word, then the tile beneath melts and gets destroyed (takes about 90 frames), and, in Classic mode, a fire that reaches the bottom triggers a game over. The score is not affected by the burning effect.
The number of new fire tiles comes from a counter tied to the level and the plays. A play using no fire tiles changes it by the length of the word minus five. A bonus match using no fire tiles adds its full tile count instead (a play that uses fire skips that update). RNG is used to choose a position from the eligible refill cells when fire spawns. 
### Textboxes
Aside from tutorials, certain textboxes can appear after played words. If a textbox is queued, inputs are blocked until the textbox has been closed.
Examples of textboxes are “Congratulations! You have just created a new best word.” or “Congratulations! You have just created a new longest word.”. The latter message in particular is tied to a game-internal five-entry “Longest Words” leaderboard: a word qualifies if it uses more tiles than an existing entry, or uses the same number of tiles and scores at least as many points (so even an eight-tile word can miss the leaderboard if all five entries already use eight tiles and score more).
# Routing
In a first pass -- the goal of which was to better understand the game’s mechanics -- I mostly prioritized immediate points early on and leaned into bonuses later, which resulted in a final time of 7:38.617. Then I tried a route that ignored bonuses and prioritized high-scoring plays; however, two-thirds into the run I realized that this was much slower (around 20%) than my first run.
With this in mind, the final route fully leans into bonus words (it gets **496,000** points from bonus awards alone, about 70% of the final score).
### RNG manipulation
I manipulate two things with timing. For a setup play, I sometimes delay submitting the word to change the refill letters. The thing this run relies on most heavily though is that, for a bonus play, I often delay submission to change which bonus target comes next (as an exception, the first target can also be manipulated by timing a textbox dismissal).
# Tools
### Word finder
The script `bookworm.py` undoubtedly sits at the heart of this run. It reads the board (letter, tile colors, level) from a screenshot of the emulator window and loads the dictionary. Then, the solver walks adjacent tiles along dictionary prefixes and scores each legal path. The output of the script is a list of playable words ranked by points and also by estimated points per frame, with keypad digits and board coordinates for each path.
With Python 3 and Pillow installed, the command on Linux is:
```bash
python3 bookworm.py "BOOKWORM_GAME.jar" --image "SCREENSHOT.png" --bonus CURRENT_BONUS_WORD --bonus-count HOW_MANY_BONUS_WORDS_WERE_PLAYED_ALREADY
```
(On Windows, the same arguments can be passed with `py -3` in place of `python3`).
Other arguments that can be passed to the script are:
- `--include` requires all listed tiles
- `--exclude` rejects plays that use listed tiles
Both “include” and “exclude” accept individual coordinates (e.g., D2 D3 D4), ranges such as `"[D2:D4]"`, and whole columns such as `"[A]"`
- `--minlength` limits the listings to currently playable words using the chosen minimum of 3–8 tiles.
- `--show-board` prints the recognized board
- `--columns` with one top-down column per line and an optional `# level: N` header
- `--tile C5=E:fire` overrides a tile if an animation or highlight makes it hard to read
Importantly, the script outputs if the current bonus word is playable, and, more importantly, if there exists word that can be played which leads to the current bonus word being playable on the next turn.
### Lua scripts
I used two Lua scripts in the making of this TAS. First, `auto-input.lua` optimally enters a word specified in an extra window (on a given TAStudio branch). The script reads the live board, checks which keypad path the game has selected, and tries earlier input rows from checkpoints to assure that the play is time-optimal. Secondly, `score-progression.lua` records the frame, current level, and total points at each score change to create a list of all words played during the TAS. The addresses relevant to these scripts (in the Java Heap) are:
| Address | Function |
| --- | --- |
| `0x020A6968` | Count in the keypad input buffer |
| `0x020730B8` | Index of the selected word candidate |
| `0x02073288` | Eating state used to confirm a submission |
| `0x020730C0` | Total points (32-bit little-endian) |
| `0x020730C4` | Visible level (32-bit little-endian) |

# Level stats
| Level | Ends on frame | Frames since previous marker | Total score | Points above level threshold |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 713 | 713 | 2,240 | 240 |
| 2 | 1,587 | 874 | 5,200 | 200 |
| 3 | 2,089 | 502 | 9,620 | 620 |
| 4 | 2,420 | 331 | 17,160 | 3,160 |
| 5 | 2,871 | 451 | 25,000 | 5,000 |
| 6 | 3,503 | 632 | 27,830 | 830 |
| 7 | 3,938 | 435 | 35,590 | 590 |
| 8 | 4,272 | 334 | 44,160 | 160 |
| 9 | 4,766 | 494 | 54,510 | 510 |
| 10 | 5,159 | 393 | 66,000 | 1,000 |
| 11 | 5,624 | 465 | 82,480 | 5,480 |
| 12 | 6,037 | 413 | 95,210 | 5,210 |
| 13 | 6,289 | 252 | 109,370 | 5,370 |
| 14 | 6,540 | 251 | 123,520 | 4,520 |
| 15 | 7,504 | 964 | 146,030 | 11,030 |
| 16 | 7,916 | 412 | 154,370 | 2,370 |
| 17 | 8,873 | 957 | 185,670 | 15,670 |
| 18 | 9,229 | 356 | 206,660 | 17,660 |
| 19 | 9,765 | 536 | 226,260 | 17,260 |
| 20 | 10,109 | 344 | 230,950 | 950 |
| 21 | 10,649 | 540 | 259,030 | 7,030 |
| 22 | 11,382 | 733 | 293,900 | 18,900 |
| 23 | 11,786 | 404 | 303,160 | 4,160 |
| 24 | 12,243 | 457 | 327,690 | 3,690 |
| 25 | 12,601 | 358 | 356,000 | 6,000 |
| 26 | 12,966 | 365 | 383,990 | 6,990 |
| 27 | 13,755 | 789 | 418,670 | 13,670 |
| 28 | 14,528 | 773 | 451,590 | 17,590 |
| 29 | 14,788 | 260 | 479,600 | 15,600 |
| 30 | 15,355 | 567 | 515,460 | 20,460 |
| 31 | 15,918 | 563 | 549,110 | 22,110 |
| 32 | 16,337 | 419 | 581,110 | 21,110 |
| 33 | 17,015 | 678 | 621,120 | 27,120 |
| 34 | 17,350 | 335 | 633,730 | 4,730 |
| 35 | 17,837 | 487 | 674,260 | 9,260 |
| 36 | 18,223 | 386 | 709,550 | 7,550 |
# Wordplays and score progression
### Level 1
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *GAME* | -- | -- | -- | Required tutorial play with the cursor |
| *HEIGHTEN* | 295 | 1,680 | 1,680 |  |
| *SHAY* | 554 | 560 | 2,240 |  |
### Level 2
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *PLAY* | -- | -- | -- | Required level 2 tutorial play |
| *COOK* | -- | -- | -- | Required level 2 tutorial play |
| *DIEGETIC* | 1,132 | 1,440 | 3,680 |  |
| *FOLDEROL* | 1,373 | 1,520 | 5,200 |  |
### Level 3
I dismiss the textbox on frame 1,625 to get *IFS* as the first bonus target
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *IFS* | 1,653 | 1,300 | 6,500 | Bonus 1, delay by 3 frames to get better bonus word |
| *SOUTANE* | 1,781 | 910 | 7,410 | Bonus setup |
| *LEI* | 1,985 | 2,210 | 9,620 | Bonus 2 |
### Level 4
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *OAT* | 2,148 | 3,240 | 12,860 | Bonus 3 |
| *PIA* | 2,289 | 4,300 | 17,160 | Bonus 4, delay play by 4 frames for better bonus word |
### Level 5
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *SONG* | 2,481 | 480 | 17,640 | Bonus setup |
| *UNTO* | 2,597 | 1,680 | 19,320 | Bonus setup |
| *HARM* | 2,739 | 5,680 | 25,000 | Bonus 5, delay by 11 frames for better bonus word |
### Level 6
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *BOOTIE* | 2,969 | 960 | 25,960 | Bonus setup, delayed by 32 frames to get L in column E |
| *OPENER* | 3,172 | 1,020 | 26,980 | Bonus setup |
| *ASPIC* | 3,335 | 850 | 27,830 | Bonus setup |
### Level 7
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *LUXE* | 3,575 | 6,800 | 34,630 | Bonus 6, 14 frames delay for better bonus word |
| *RETILE* | 3,745 | 960 | 35,590 | Bonus setup |
### Level 8
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *NAOS* | 3,997 | 7,520 | 43,110 | Bonus 7 delay 17 frames for better bonus word |
| *OOH* | 4,153 | 1,050 | 44,160 | Bonus setup |
### Level 9
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *TAMP* | 4,347 | 8,800 | 52,960 | Bonus 8 |
| *TRIO* | 4,507 | 600 | 53,560 | Bonus setup |
| *JOE* | 4,641 | 950 | 54,510 | Bonus setup |
### Level 10
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *PEST* | 4,832 | 10,440 | 64,950 | Bonus 9, delay 7 frames for better bonus word |
| *EARTH* | 4,988 | 1,050 | 66,000 | Bonus setup |
### Level 11
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *RUSES* | 5,222 | 10,900 | 76,900 | Bonus 10 |
| *CORNICHE* | 5,410 | 5,580 | 82,480 |  |
### Level 12
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *CWM* | 5,680 | 780 | 83,260 | Bonus setup |
| *TOOLS* | 5,852 | 11,950 | 95,210 | Bonus 11, delay play by 31 frames to get better bonus word |
### Level 13
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *ROBED* | 6,114 | 14,160 | 109,370 | Bonus 12, delay play by 13 frames to get better bonus word |
### Level 14
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *LINED* | 6,355 | 14,150 | 123,520 | Bonus 13, delay play by 4 frames to get better bonus word |
### Level 15
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *JOB* | 6,613 | 840 | 124,360 | Fire tile + delay by 18 frames to make N spawn for bonus word |
| *LUNATE* | 6,741 | 1,500 | 125,860 | Bonus setup, delay play by 11 frames to make A and L spawn for bonus word |
| *YAY* | 6,918 | 840 | 126,700 | Bonus setup |
| *HURT* | 7,034 | 1,560 | 128,260 | Bonus setup |
| *SYCE* | 7,194 | 2,160 | 130,420 | Bonus setup |
| *TONAL* | 7,346 | 15,610 | 146,030 | Bonus 14, delay play by 3 frames to get better bonus word |
### Level 16
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *LEGGED* | 7,569 | 2,900 | 148,930 | Fire tiles |
| *VERRUCAE* | 7,732 | 5,440 | 154,370 |  |
### Level 17
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *RIBBER* | 7,983 | 1,860 | 156,230 | Bonus setup, gets missing A and L for bonus word |
| *BUTCH* | 8,156 | 4,080 | 160,310 |  |
| *PINNATE* | 8,318 | 2,100 | 162,410 |  |
| *INTERNS* | 8,511 | 4,480 | 166,890 |  |
| *CANAL* | 8,708 | 18,780 | 185,670 | Bonus 15, delay play by 21 frames to get better bonus word |
### Level 18
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *HEM* | 8,928 | 3,640 | 189,310 |  |
| *DUETS* | 9,055 | 17,350 | 206,660 | Bonus 16 |
### Level 19
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *RITE* | 9,389 | 1,000 | 207,660 | Delay 100 frames to spawn F |
| *FAVES* | 9,584 | 18,600 | 226,260 | Bonus 17, Delay 7 frames for better bonus word |
### Level 20
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *LEAST* | 9,828 | 1,890 | 228,150 | Fire tile |
| *SAW* | 9,991 | 2,800 | 230,950 |  |
### Level 21
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *HEX* | 10,165 | 1,050 | 232,000 | Fire tiles |
| *HEIRS* | 10,299 | 19,550 | 251,550 | Bonus 18, delay 7 frames for better bonus word |
| *EIGHTS* | 10,481 | 7,480 | 259,030 |  |
### Level 22
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *PROOF* | 10,712 | 7,350 | 266,380 |  |
| *AUK* | 10,874 | 960 | 267,340 |  |
| *YOD* | 10,977 | 960 | 268,300 | Fire tiles |
| *YUP* | 11,104 | 5,100 | 273,400 | Bonus setup |
| *DELIS* | 11,217 | 20,500 | 293,900 | Bonus 19, delay 11 frames for better bonus word |
### Level 23
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *HIATAL* | 11,451 | 3,500 | 297,400 | Fire tiles |
| *PAGE* | 11,621 | 5,760 | 303,160 | Bonus setup, make O appear |
### Level 24
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *CEDED* | 11,849 | 1,800 | 304,960 | Bonus setup |
| *NOHOW* | 12,075 | 22,730 | 327,690 | Bonus 20, delay play by 63 frames for immediate bonus word |
### Level 25
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *FIE* | 12,298 | 4,160 | 331,850 | Fire tile |
| *THAIS* | 12,439 | 24,150 | 356,000 | Bonus 21, delay play by 15 frames to get better bonus word |
### Level 26
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *PIXY* | 12,659 | 2,700 | 358,700 | Bonus setup |
| *WHICH* | 12,803 | 25,290 | 383,990 | Bonus 22, delay play by 8 frames for better bonus word |
### Level 27
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *TELETEXT* | 13,062 | 4,600 | 388,590 | Delay play by 22 frames to get U and S for bonus word |
| *FIN* | 13,279 | 1,750 | 390,340 | Fire tile + bonus setup |
| *HANGER* | 13,395 | 3,280 | 393,620 | Bonus setup |
| *JUTES* | 13,595 | 25,050 | 418,670 | Bonus 23, delayed by 66 frames for better bonus word |
### Level 28
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *MINT* | 13,815 | 1,480 | 420,150 |  |
| *SCOTTIE* | 13,967 | 2,800 | 422,950 | Fire tile + delay play by 11 frames to spawn W for bonus word |
| *HOG* | 14,162 | 2,590 | 425,540 |  |
| *LYSED* | 14,367 | 26,050 | 451,590 | Bonus 24, delay by 82 frames for immediate next bonus word |
### Level 29
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *CREWS* | 14,625 | 28,010 | 479,600 | Bonus 25, delay 34 frames for better bonus word |
### Level 30
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *DEMOTE* | 14,855 | 3,360 | 482,960 | Fire tiles |
| *CHANT* | 15,032 | 3,080 | 486,040 | Bonus setup |
| *OARED* | 15,193 | 29,420 | 515,460 | Bonus 26, delay 11 frames for better bonus word |
### Level 31
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *REHABS* | 15,420 | 2,700 | 518,160 |  |
| *MATAI* | 15,594 | 2,000 | 520,160 |  |
| *EDITS* | 15,759 | 28,950 | 549,110 | Bonus 27, delay by 11 frames for better bonus word |
### Level 32
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *CANTO* | 15,982 | 2,100 | 551,210 |  |
| *OREOS* | 16,168 | 29,900 | 581,110 | Bonus 28, delay by 24 frames for better bonus word |
### Level 33
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *AHEM* | 16,395 | 1,760 | 582,870 | Bonus setup |
| *STUDY* | 16,536 | 2,350 | 585,220 | Fire tile |
| *MASER* | 16,695 | 2,940 | 588,160 |  |
| *BRUTE* | 16,857 | 32,960 | 621,120 | Bonus 29 |
### Level 34
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *GAWK* | 17,073 | 6,630 | 627,750 |  |
| *OUCH* | 17,207 | 5,980 | 633,730 |  |
### Level 35
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *FAN* | 17,406 | 3,010 | 636,740 |  |
| *NIMBI* | 17,579 | 37,520 | 674,260 | Bonus 30 |
### Level 36
| Word | Score frame | Points gained | Total | Routing note |
| --- | ---: | ---: | ---: | --- |
| *WETA* | 17,895 | 1,840 | 676,100 |  |
| *RATTY* | 18,058 | 33,450 | 709,550 | Bonus 31 |
# Possible improvements
- *Test more RNG outcomes.* More delays or a different opening time could produce better targets. Bonuses 6, 14, 15, 17, and 19 had relatively long setups. The delays on NOHOW and LYSED showed that waiting for an immediately playable target can beat spending another turn on setup.
- *Search further ahead.* I usually re-analyzed after each move. A search that keeps several paths per word could compare which letters and gems survive and how many plays each path needs to reach the next bonus.
- *Read the RNG state directly.* With the generator and its call order mapped, a tool could test refill letters, gem placements, and the next bonus from a savestate and compare the resulting routes
