Run starts at power-on with an empty save and uses controller input only, on an unmodified US ROM. The last input is at 1:27​.4, and "The End" appears about 5 seconds later.

It has NOT been tested on a real console yet. It was played in a version of the ares emulator that we changed to match sound timing measured on real consoles. In normal ares the glitch misses.

What happens
With headset sound on, extreme speed in Vanish Cap Under the Moat puts the sound far off to one side. The sound chip then reads the picture on screen as if it were commands and writes 32 bytes into memory. One of those bytes turns on the game's hidden stage select, where we pick "The End". There is no Bowser fight and there are no credits. The bars and numbers on screen are debug displays that the same write turns on.

0:00​ Power-on, headset sound, castle grounds
1:10​ Vanish Cap Under the Moat
1:23​ The glitch, stage select and "The End"

Input files, emulator patch and full write-up
https://github.com/Phocito1/sm64-saveflag-tas

Credits
The headset sound glitch was first described by Ridley and StevenNL2000.

The start of the run uses input from the 1 Key TAS by Tyler Kehne, MKDasher, sonicpacker, Snark, SilentSlayers, Gahne D., Eru, ToT, Plush and sm64expert (https://tasvideos.org/3264M, CC BY 2.0, https://creativecommons.org/licenses/by/2.0/), resynced to the US version by rcombs. We cut it and joined it with our own input.

Console sound measurements: Accu64 by Ridley. Emulator: ares.

Opus 5.6 on Ultracode prompted for research, scripting, and testing with the glitch.
