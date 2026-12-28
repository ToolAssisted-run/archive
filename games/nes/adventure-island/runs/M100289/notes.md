The whole game from power-on, all 32 rounds, no life lost, in **128,742 input frames (35:42.17)**, timed to the last input. The ending starts on frame 129,031.

## Comparison
- Our own [M100276](https://toolassisted.run/runs/M100276/) (December 27, 2026): 128,860 input frames (35:44.14). This run is **118 input frames (−1.96 s) shorter**.
- [TASVideos 3667M](https://tasvideos.org/3667M) by ktwo ([M3667](https://toolassisted.run/runs/M3667/) here): 128,945 input frames (35:45.55). This run is **203 input frames (−3.38 s) shorter**.

All three movies replayed on the timing of BizHawk's NesHawk core:

| Point | 3667M | M100276 (ours) | This run | vs M100276 | vs 3667M |
|---|---|---|---|---|---|
| World 1 boss beaten | 15,032 | 15,037 | 15,037 | 0 | +5 |
| World 2 boss beaten | 30,946 | 30,977 | 30,953 | −24 | +7 |
| World 3 boss beaten | 47,170 | 47,153 | 47,123 | −30 | −47 |
| World 4 boss beaten | 63,184 | 63,163 | 63,117 | −46 | −67 |
| World 5 boss beaten | 79,356 | 79,351 | 79,292 | −59 | −64 |
| World 6 boss beaten | 95,454 | 95,464 | 95,386 | −78 | −68 |
| World 7 boss beaten | 111,815 | 111,812 | 111,718 | −94 | −97 |
| World 8 boss beaten | 128,951 | 128,864 | 128,746 | −118 | −205 |
| Ending starts | 129,243 | 129,149 | 129,031 | −118 | −212 |

3667M was made on the QuickNES core. On NesHawk it needs one more frame at power-on and one more in world 7, so its frames in the table are 1 or 2 higher than in its own movie. The 203 is against its own count.

## What is new since M100276
- **World 1 is unchanged** through the 1-4 boss (first differing input is frame 16,007, in 2-1).
- **98 frames gained outside the boss fights** across worlds 2 to 8: counted from the start of play in one round to the next, **8-2** is 21 frames faster, **6-2** is 15 faster, **2-1** and **2-2** are 12 faster each, **5-3** is 10 faster, **6-1** is 4 faster, **3-2** and **8-1** are 3 faster each, and **7-1** and **7-3** are 2 faster each; the walks to the boss are 5 faster in **7-4** and 4 faster in **3-4**.
- **20 frames gained in the boss fights:** World 4's boss is 16 frames faster (and 2 frames shorter in its post-clear transition) and World 7's is 6 frames faster, with 1 frame given back each in World 3 and World 6 for faster entries.

## Where the frames come from against 3667M
- **The boss fights: 122 frames.** All eight are shorter, by 5 to 27 frames from the boss waking to the last hit.
- **Two axes in the air as the boss wakes.** Both are thrown just before he does, in every world. He then takes a later place in the game's list of objects, behind the two axes. Our fastest fights began this way.
- **Outside the boss fights: 83 frames faster in sum.** M100276 was 15 frames slower than 3667M outside the boss fights; the 98 frames gained since M100276 put this run ahead there too. The walk to the boss is 32 frames faster in 8-4, 26 in 3-4, 15 in 4-4 and 12 in 7-4; from round start to round start, 8-2 is 21 faster, 3-1 and 8-3 are 17 faster, and 8-1 is 16 faster, while 6-1 is 11 slower and 4-1 is 9 slower.
- 122 + 83 is 205, as in the table's last boss. Two of these are the frames that NesHawk adds to 3667M, which leaves 203.

The route is that of 3667M: stone axes to the end, no fireballs, and the bonus stages of 2-3 and 7-3 to skip the last part of those rounds.

## Checks
Replayed from a cold power-on in BizHawk 2.11.1 (NesHawk) to the ending (1,145 lag frames). Left and Right, or Up and Down, are never pressed together. The encode was drawn by our own emulator, Subframe, from the same movie and checked against BizHawk.

## Thanks
- ktwo, for 3667M and its notes: the running speeds, the two bonus stages, and why the stone axe beats the fireball.
- nesrocks, for [560M](https://tasvideos.org/560M), the run before it.

None of their input is used here.
