Single-player run using the Stage 1→8 warp rocket, no life lost, in **14,040 input frames (3:53.62)**, timed from power-on to the last input. Big Foot falls on frame 14,001; after the last button press on frame 14,040, the snake coasts into the Moon UFO and triggers the credits on frame 14,677.

Category: warps, 1 player ("Complete the game as fast as possible with 1 player; warps allowed."). Unmodified USA ROM (`Snake Rattle n Roll (USA).nes`).

## Comparison
TASVideos [122M](https://tasvideos.org/122M) by devindotcom (2004, Famtasia 5.1): 18,506 frames (05:08.43 at 60 fps). This run is **4,466 input frames (−74.31 s) shorter**. Because 122M does not sync on modern emulators, its intermediate stage splits below are from its Famtasia timeline (±40 frames per split; exact total 18,506 frames).

| Stage | 122M | This run | Diff | Cumulative |
|---|---:|---:|---:|---:|
| Power-on → Stage 8 exit (via Stage 1 warp) | 7,825 | 6,121 | −1,704 | −1,704 |
| Stage 9 (Stage 8 exit → Stage 9 exit) | 4,510 | 3,677 | −833 | −2,537 |
| Stage 10 (Stage 9 exit → Stage 10 exit) | 4,428 | 3,089 | −1,339 | −3,876 |
| Stage 11 (Stage 10 exit → Big Foot defeated) | 1,227 | 1,114 | −113 | −3,989 |
| Big Foot defeated → Last input | 516 | 39 | −477 | −4,466 |
| **Total (to last input)** | **18,506** | **14,040** | **−4,466** | **−4,466** |

## Where the time comes from
- **Stage 1 warp rocket:** Reaches the rocket trigger (`x >= 941`, checked on even frame-counter frames) in 463 frames from control (ROM floor: 461 frames).
- **Stage 8 mouth-carry & fade-phase PRNG steering:** Holding non-Start buttons during unskippable pool fade-ins steers the 32-bit PRNG (`$0012–$0015`) at zero frame cost; catching a fish during the 93–95 frame door wait carries growth units (`$048B`) into the next pool after tail length resets to 0.
- **Stage 8 fountain culling:** Fountains only fire while on-screen under the 2-fish active cap (`$00B5`), and scrolling slow colour-3 fish off-screen frees a slot immediately.
- **Stages 9–10 switchback drops & climbs:** Uses the ROM's fall-start height reset (`00:9DAC–9DFC`) to stay under the 65-pixel fatal fall limit while reaching the Stage 9/10 dispensers and climbing to the hanging exit doors.
- **Stage 11 Big Foot 4-frame tongue loop & Moon ice coast:** Striking Big Foot every 4 frames nets +10 damage per 4 frames against the −1/frame decay for a 26-hit kill, followed by a hands-off coast across Moon ice (`$00FA=0x80`, 4/256 friction) into the UFO boarding box.

## Checks
Replayed from power-on in BizHawk 2.11.1 (NesHawk) to the credits (958 lag frames, 0 deaths, 2 lives left). Left and Right, or Up and Down, are never pressed together (0 and 0). Video drawn by Subframe, checked against BizHawk 2.11.1 (NesHawk).

## Thanks
- devindotcom, for TASVideos [122M](https://tasvideos.org/122M) (2004).
- Aglar, for TASVideos [1694M](https://tasvideos.org/1694M) (2010, warpless 1 player), whose pool mouth-carry technique and stage knowledge informed our work.
- Alyosha & MESHUGGAH ([3026M](https://tasvideos.org/3026M)), nitsuja, and hanzou, for the runs before it.

The inputs were found by our own search; none are copied.
