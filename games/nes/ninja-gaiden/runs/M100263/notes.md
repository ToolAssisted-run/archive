This improves [M100245](https://toolassisted.run/runs/M100245/) by one frame, from 39,082 to 39,081. **eien86 and Scumtron** made the original movie, including the 6-3c wall boost. Their route and most of their inputs carry over. I'm ChaseWNorton. I used OpenAI Codex to trace camera and collision timing, search controller inputs, and replay the changes through the ending.

The Act III and IV bosses also go down a frame earlier, but the two movies are tied again at the Act V boss. The frame that survives to the end comes from Act VI.

### 6-3c · The half-pixel turn

The game skips enemy movement and collision checks when it draws a new column of scenery. Removing the wait at frame 36,083 moves the redraw ahead one frame, but the enemy is still 21 pixels away. The hit requires a gap of 19 pixels or less.

Up + Down + Left at 35,823 keeps the one-pixel step after knockback. I changed the turn at 35,984–35,985, removed the wait, and tapped Right at 36,119 for a half-pixel step. Ryu crosses the earlier column boundary once instead of three times. That gives the enemy two extra movement updates.

The next redraw happens at 36,131. On 36,132, Ryu is at X=552, Y=145, the enemy is 19 pixels away, and Ryu takes one point of damage. Right + A on 36,133 kicks him off the wall. He climbs the next ladder and crosses the gap one frame ahead, at the same height as in M100245.

### Carrying the frame

I retimed the jumps, the returning Windmill Shuriken pickup, and the Fire Wheel setup. The carried Fire Wheel hits Masked Devil on 37,274 and 37,279. All three bosses go down one frame earlier.

| Event | M100245 | This movie |
|---|---:|---:|
| Enemy boost | 36,133 | 36,132 |
| 6-3c exit | 36,434 | 36,433 |
| Kick across the gap | 36,521 | 36,520 |
| Masked Devil defeated | 37,336 | 37,335 |
| Jaquio defeated | 38,185 | 38,184 |
| Jashin defeated | 39,081 | 39,080 |

### Playback

Frame indices start at zero. The last B press is input 39,081. I replayed both movies from power-on on the US NES version in QuickerNesHawk caa08140. The recording matched the tested game state on every frame, including 600 neutral frames after the last input. Removing that B press left Jashin at 1 HP and Ryu subsequently died.

The attached BK2 contains the same 39,081 controller inputs. The playback checks above used QuickerNesHawk.

Thanks to eien86 and Scumtron for [M100245](https://toolassisted.run/runs/M100245/) and the [earlier TAS](https://tasvideos.org/4751M). The controller inputs are adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
