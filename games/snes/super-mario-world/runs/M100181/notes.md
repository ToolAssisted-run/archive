Hi! This TAS demonstrates the limits of the SNES by making it load a fully functional music player inside Super Mario World!

### Arbitrary Code Execution

The arbitrary code execution used here relies on the **8-controller data exploit** (`$4218–$421F`).

The player runs in a continuous loop, reading controller inputs to move the cursor and draw its menu.

To play a track, it writes the track number to the sound interface register `$2142`. For tracks belonging to another music bank, it calls the game's own routine to load that bank into the SPC700 sound processor, waits for the process to finish, and then sends the track number.

### Memory Addresses

| Address | Description |
|---|---|
| `$7F8182` | Execution hook, containing the first instruction of a routine called by the game every frame. |
| `$7F9000` | Turbo transfer receiver. |
| `$7F8F00–$7F8F03` | Byte counters maintained by the receiver. |
| `$7FA000` | Main player program. |
| `$7F8F40` | Routine used to return control to the game in versions that support it. |
| `$7E1F00` | Short jump used to call the game's sound routines. |
| `$0A85` and `$8072` | Loader exit sequence and its destination routine. |
| `$2140–$2143` | SPC700 communication registers. |
| `$2100–$2133` | Video and display configuration registers. |
| `$210F` | Screen scrolling register. |
| `$4300–$4314` | DMA channel configuration registers. |
| `$420C` | HDMA channel enable register. |

I hope you enjoy it! :)
