## Author's comments

Mega Ari is a challenging little NES homebrew game featuring Alice Margatroid from the Touhou Project.

This submission completes Extra Mode, which introduces more demanding room layouts, additional obstacles and considerably tighter movement requirements.

I originally created this TAS entirely by hand, relying on my own inputs, experimentation and experience as a TASer.

I later revisited the game with AI-assisted tools to investigate its mechanics, collision detection, room transitions and potential improvements.

## Optimization

Extra Mode requires particularly careful management of horizontal position, facing direction and vertical velocity between rooms.

The largest individual room improvement was found in Room 15, where the completion time was reduced from 138 to 96 frames, saving **42 frames**.

Room 23 proved to be particularly interesting. It is possible to exit the room **20 frames earlier**, but doing so leaves Alice unable to reach the final platform.

During testing, 50 different earlier exit configurations were investigated. None resulted in a successful landing.

Even the closest alternative, which exited four frames earlier, missed the platform by just four pixels.

Three alternative routes were also discovered that matched the original final input frame, although they triggered the ending two, four and six frames later, respectively.

Releasing Left just one frame earlier causes Alice to miss the final platform by two pixels.

It doesn't get much closer than that!

---

## Technical information

- **Author:** Shinryuu
- **Game:** Mega Ari
- **Category:** Extra Mode
- **Platform:** NES
- **Region:** NTSC
- **Emulator:** BizHawk 2.11.1
- **Core:** NesHawk
- **Movie length:** 8,523 frames
- **Completion time:** 02:21.816
- **Starting condition:** Power-on

The movie has been verified from power-on without the use of resets.

---

Enjoy!

**Shinryuu**
