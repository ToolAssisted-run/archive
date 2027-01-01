## Author's comments

Mega Ari is a challenging little NES homebrew game featuring Alice Margatroid from the Touhou Project.

The goal is to descend through a series of rooms as quickly as possible while avoiding lasers, spikes and other obstacles.

I originally created this TAS entirely by hand, relying on my own inputs, experimentation and experience as a TASer.

I later revisited the game with AI-assisted tools to investigate its mechanics, collision detection, room transitions and potential improvements.

## Optimization

One interesting aspect of this game is that leaving a room as quickly as possible doesn't necessarily result in a faster overall completion time.

Horizontal position, facing direction and vertical velocity are carried over between rooms.

Room 8 is a particularly good example of this. It is possible to exit the room **80 frames earlier**, but doing so leaves Alice in an unfavorable position in Room 9, where she inevitably collides with a laser.

All 106 earlier exit configurations investigated during testing resulted in failure.

Sometimes you have to go slower to go faster!

---

## Technical information

- **Author:** Shinryuu
- **Game:** Mega Ari
- **Category:** Normal Mode
- **Platform:** NES
- **Region:** NTSC
- **Emulator:** BizHawk 2.11.1
- **Core:** NesHawk
- **Movie length:** 8,677 frames
- **Completion time:** 02:24.379
- **Starting condition:** Power-on

The movie has been verified from power-on without the use of resets.

---

Enjoy!

**Shinryuu**
