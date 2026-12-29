Introduction
This submission improves the previous Super Mario World “game end glitch” TAS by Doomsday31415, BrunoVisnadi and Masterjun by 3 frames (approximately 0.05 seconds), beating a record that has stood since June 2019.

The improvement was achieved through computer-assisted optimization of the final gameplay sequence and a shorter arbitrary code execution (ACE) payload.
Game objectives
- Aims for the fastest possible completion
- Uses a game-ending glitch
- Abuses arbitrary code execution
- Allows simultaneous opposite directional inputs
- Starts from power-on
Emulator and game information
- Emulator: BizHawk 2.11.1
- Core: BSNESv115+
- ROM: Super Mario World (USA).sfc
- SHA1: 6B47BB75D16514B6A476AA0C73A683A2A4C18765
Improvements
Gameplay optimization (2 frames)
The run follows the previous publication's route until the final section of Yoshi's Island 2.

Through extensive automated input searches, I optimized Yoshi's movement, shell manipulation, fireball interactions, tongue timing and Mario's dismount.

These optimizations allow the game-ending glitch to be triggered two frames earlier while preserving the conditions required for successful arbitrary code execution.
ACE payload optimization (1 frame)
The previous publication requires three frames of controller input for its final ACE payload.

By optimizing the payload, I reduced this to just two frames while still successfully triggering the game's ending sequence.
