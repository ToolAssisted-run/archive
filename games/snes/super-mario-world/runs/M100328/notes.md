Hi everyone! In this TAS, I used and abused arbitrary code execution (ACE) to play Henry's speech from the FNAF 6 ending inside Super Mario World :D

# Game and emulator

- Emulator: BizHawk 2.11.1 (SubBSNESv115+)
- Controllers: multitap on both ports (8 controllers)
- ROM SHA1: `6B47BB75D16514B6A476AA0C73A683A2A4C18765`

---

# How does it work?

## 1. Writing with a controller

The SNES reads the controllers into memory. With ACE, the CPU executes those bytes as instructions, so each button combination becomes code the SNES understands.

## 2. Loader

A first loader writes a small program (under 2 KB, audio driver included) into WRAM at `$7F8182`.

## 3. Streaming

From then on, the program only receives data until the end of the TAS: 152 bytes per frame, read from 8 controllers through 2 multitaps using subframe inputs. 88 bytes are for audio and 64 for video.

## 4. Video

256x168, with 16 colors per scene. Only the tiles that most need to change are sent, compressed when possible. The blocky areas in the fire are the limit of this data rate.

## 5. Audio

8 kHz voice (BRR), played by the sound chip while the next data is still arriving.

---

# Fun facts :P

- Henry's voice alone is 616 KB, more than the whole Super Mario World ROM (512 KB) :O
- About 1.2 MB goes in through the controllers, over twice the size of the game ;-;
- The program that plays everything is only 1,984 bytes, audio driver included.
- Each 152-byte packet arrives within a single frame, roughly 1/60 of a second.
- The video is never fully stored on the SNES: it arrives while you watch.

---

Claude helped me with this project (it did NOT do everything) :)

Five Nights at Freddy's belongs to Scott Cawthon. Non-profit fan project (obviously lol)
