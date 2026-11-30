- **Screen Size:** 176x220
- **Frame Limit:** 50 FPS
- **MIDI Synthesizers:** 2
- **Repaint on MIDP Display setCurrent:** ON
	- Even though it's not required, but it improves the experience in this game's menu.
- **Override Mobile Platform checks:** OFF
- **Use custom MIDI soundfont:** ON
	- "Beatnik Editor.sf2" (MD5 hash for this file: `5fb6faf73e03230df25918684187041a`)
- **The machine's clock starts at:** 2008-01-01 00:01:39 UTC

## Run notes:

Before I start talking about it, here's the following official text from a 'Help' screen pulled from this game from Brazil:

```
PalmSoft Drag Racer Underground is a follow numbers style game. During the race, press on the keyboard the highlighted number on the upper right area to accelerate your car; if the wrong number is presses, the car will slow down. On the menus, the number 7 key returns to the previous.

In this game, items can be bought to improve your car performance, being:

Nitro: when activated, it doubles the car's acceleration. To activate it during the race use the number 7 key.
Engine: improves your acceleration.
Aerodynamics: reduces the air friction, improving your performance.
Tires: reduces the deceleration, in case a wrong key has been pressed.
The initial amount of cash is $3,500. In order to get more, you've got to be the champion on single races or championships.

The longer and more difficult the race, more money you get.

Championships earn you more money than single races. Beat your opponents one by one and good racing!
```

This is basically a quick-time-event-styled drag racing game for J2ME, MIDP-based phone platforms.\
This game features a Championship that consists of 20 races in total, split in 4 rounds, 5 races per round with progressively increasing difficulties, which is what this movie does to reach that goal and ending this input movie early just enough to win the final Championship race in this game.\
**This movie does not seriously focuses on optimizations and it's intended to showcase what TASing capabilities can do for setting up and creating movies on platforms such as J2ME easier for less experienced people, so there's room for improvements:** better starting system date and time, better luck manipulations, better performance upgrade choice etc.

At the start, when entering the name as "TAS" (for speed/entertainment tradeoffs), due to how inputs behave in a LCDUI screen within a core (FreeJ2ME-Plus), I have to remove an extra unintended character text that I cannot avoid every time.\
Navigating in the menu was so fast that you can't properly see what's going on exactly: [1] Bought the 2nd D Class car ($3500 - $2000 = $1500), [2] bought and installed Nitro Level 2 ($1500 - $1500 = $0) and [3] entered Championship Round 1.\
Imagine pressing the correct buttons at inhuman level of speed during gameplay like shown in this video on the real phone hardware would likely be a trouble pressing multiple key button presses at the same time, as that core used for making this TAS movie (FreeJ2ME-Plus) is a re-implementation of MIDP calls and functions, so that it can run any MIDP app/game on your computer (with your chosen JRE) at your raw CPU speeds, not really emulating real phone hardware.\
After the final Championship race (20th race), the ending very briefly shows the text USTED GANÓ!!! (YOU WON!!!) on the screen and that's it, basic and boring ending screen.\
An extended movie input that visibly shows going 2 extra single races (Hard - 4000m) with 2 different cars (slowest D Class car without upgrades & the fastest A Class car with all, maximum upgrades) after reaching the goal is included and shown in this video encode that you're watching.
