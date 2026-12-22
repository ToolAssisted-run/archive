# Earthworm Jim (Genesis, USA) TAS in 24:19.46: how the tricks work

This page explains the full-game tool-assisted movie of Earthworm Jim (Sega Genesis / Mega Drive, USA ROM), level by
level: what the game does at each key spot and how the movie uses it.

- Emulator: BizHawk 2.11.1, Genplus-gx core.
- Length: 87455 frames, from power-on to the last input. The console runs at about 59.92 frames per second.
- Difficulty: Normal. Goal: fastest time, all levels in the usual order.
- The movie takes damage to save time, uses programming errors, manipulates luck, and dies once on purpose.

All times below are in frames unless they say otherwise. Distances are in pixels (px), speeds in pixels per frame
(px/f).

Most of the route is a combination of strategies found over the years by the Earthworm Jim speedrunning community
([leaderboards and guides on speedrun.com](https://www.speedrun.com/ewj1)). The movie executes them frame by frame, fits
the random numbers to them, and adds a few new ones.

Tools were used heavily. The game's code was disassembled and rewritten in a readable form, the bosses, objects and
random numbers were modelled, and the inputs were searched on those models. The finished movie was played back from
power-on. Where this page says "the earliest possible", the limit comes from the code. Where it says "the best found",
it is a search result and not a proof.

## Contents

- [General mechanics](#general-mechanics)
- [New Junk City](#new-junk-city)
- [Andy Asteroids (all 7 races)](#andy-asteroids-all-7-races)
- [What the Heck?](#what-the-heck)
- [Evil the Cat](#evil-the-cat)
- [Down the Tubes](#down-the-tubes)
- [Tube Race](#tube-race)
- [Snot a Problem](#snot-a-problem)
- [Level 5](#level-5)
- [Chicken Fly](#chicken-fly)
- [For Pete's Sake!](#for-petes-sake)
- [Intestinal Distress](#intestinal-distress)
- [Buttville](#buttville)

## General mechanics

### Speed

- Jim's own speed never exceeds 3 px/f, on the ground or in the air. A jump from a run keeps 3 px/f, a jump from
  standing gives only 2 px/f until Jim walks on a floor again.
- Catching a chain in a jump also drops him to 2 px/f until the next floor. So if a running jump follows, he walks onto
  the chain instead of jumping to it.
- He goes faster only on a ride or with a push from outside: a steep slope, a knock-back, a hook release. The push is
  added to Jim's own speed and fades over about half a second. Several tricks below are ways to get such a push in the
  right direction.

### Edge jumps

If Jim walks off an edge, his fall starts from zero vertical speed. If he jumps a little earlier, he crosses the edge
already falling and lands sooner. Most of the drops in the movie start with such a jump.

### Whip glide

Normally a landing ends the whip. It doesn't if Jim is in the air with no jump active: he walked off a ledge, or a low
ceiling cut his jump short. If he whips then, he slides on along the floor at full speed, still in the whip pose, for up
to 44 frames. In that pose his hitbox is lower and shorter in front, so he passes under mines and other things that
would hit a running Jim.

### Whip in the air

At the top of a jump, a whip holds Jim there 1-2 frames longer, about 4 px higher. That is sometimes just enough to land
on top of a platform instead of grabbing its edge. A ledge climb takes about 45 frames and nothing cancels it, so every
climb that can be avoided is a gain.

### Chains and bars

- On a chain the jump button only lets go. But there is one frame when Jim is already past the last cell while the game
  still treats him as hanging. A jump on that frame is a real, full jump.
- Going right, it is faster to let go, whip, and catch the chain again than to move hand over hand: about 2.2 px/f
  against 1.67. Each catch resets the walking speed to 2 px/f, so this is not used where a running jump follows.

### Hooks

- A hook can be grabbed only on an even frame and only with the whip fully out. Jim's approach is timed for that.
- The swing always takes 37 frames.
- If the jump button is held during the swing, Jim jumps by himself on the first frame the game allows after the
  release. This is a full jump that starts in the air, so he gets much higher than the swing alone can throw him.

### Helicopter

The helicopter works only while Jim is falling. It slows the fall. The movie uses it to stretch a jump, to avoid a hard
landing after a long drop, and to stop dead in the air: one press cancels any sideways push Jim is carrying (see the
escalator in Level 5).

### Passing through ceilings

The game pulls Jim's feet up to a floor that is up to 14 px above them, even while he is still rising. If a jump brings
his feet that close under a thin floor, he pops up through it and stands on top.

### Damage

- On the ground a hit stops Jim for about 40 frames. In the air a hit costs energy and no time at all.
- Spikes and knock-back tiles are different: they don't stop Jim, they throw him. So they can be used as springs and
  boosts.
- After a hit Jim is invulnerable for 75 frames.
- Lost energy is paid at 1 point per frame. That matters for the death in Buttville.

So energy is a resource. If dodging something would cost time, Jim takes the hit in a jump, and one cheap hit can carry
him through a more expensive one. Energy is picked up where it costs nothing, because a few places need a certain
amount.

### Random numbers

The generator is `state = state * 13 + 7`, with a 32-bit state. It does not run by itself: it moves only when something
in the game asks for a number. Many of those requests depend on Jim: standing idle, being hit (the hurt sound is picked
at random), shell casings when he shoots, orbs and crashes in the asteroid races.

The state at a given moment is called the seed below. The seed in a level depends on everything Jim did before it. This
explains the odd moves in the movie: a few extra orbs in a race, a shot at nothing. They cost no time and set up the
numbers for a later level.

### Lag

Lag frames come from too many objects at once or from big graphics uploads. If two uploads fall on the same frame, one
harmless press can separate them, because it changes the picture Jim shows on that frame. Shots are also objects, so Jim
shoots only as much as he needs to.

## New Junk City

### Up to the toilet

- **Pit with spikes.** Jim takes low hops across the spikes under the bars. He touches them three times but pays only
  once, because the 75 invulnerable frames after the first touch cover the others. He never has to climb up to the bars.
- **Launching the cow.** The camera is locked until the refrigerator falls on the see-saw and launches the cow. The
  movie does it in 83 frames: 7 to come into whip range, then the whip knocks the refrigerator loose, and the rest is
  its fall. Nothing after it can start sooner.
- **Tires and the zip line.** Jim bounces up on the tires and lands on the zip-line trolley. It speeds up to 5 px/f,
  faster than he can run, so he rides it to the end.
- **Deer head.** He grabs the hook on the antlers on the first even frame when the whip reaches it.
- **Chain to the trolley.** From the hook he glides with the helicopter onto the chain, and at its end he uses the
  one-frame jump to land directly on the first of three hanging trolleys. This skips the ledge between them and its
  climb. The trolleys stand still until he touches them, so he just hops from one to the next.
- **Toilet.** Two edge jumps lead down the last shaft, then a short hop into the bowl. The jump into the shaft is as
  tight as it gets: Jim clears the end of the floor by one pixel. The warp starts when Jim's feet touch the bowl. It
  takes him past the rest of the first half of the level. Every press frame and jump length of the last hop was checked,
  and none touches the bowl earlier.

### Billy the Bin

Billy has four stages with separate health: 10, 150, 250 and 250. The gun is a beam of seven bullets, and each one
inside Billy hurts him. Head-on this gives at most 4 health per frame.

- **Stages 1 and 2: shot while he is still falling.** Jim runs under Billy and switches the aim between "up" and
  "up-right". The beam turns gradually, so for a while two streams hit at once, up to 6 health per frame. The two stages
  last 30 and 34 frames.
- **Stage 3.** A pause of 44 frames comes first, which Jim uses to walk back to his place. Then 250 health at 4 per
  frame is 62 frames of holding fire, and that cannot be shortened.
- **Stage 4.** Now only shots from the front count. Billy walks at Jim, passes him and turns around at a fixed time. Jim
  shoots him on the way in, jumps straight up so that Billy passes underneath, and shoots again when he has turned. The
  jump has to be exact: any touch sends the fight back to stage 1.

### Chuck

Chuck can only be hurt by crates that bounce off the spring into him. He has 5 health points and needs 6 hits. The whip
and the gun do nothing to him except make him spit fish.

- **Crates set the pace.** The magnet brings a new crate about every 316 frames and drops it 160 frames after it
  appears. Jim whips the crate or pushes it with the gun so that it falls on the spring at the right angle.
- **Hits 1 and 2** simply follow the crates.
- **After hit 3 Chuck starts to walk** back and forth, and he can be hit only in short windows, one about every 252
  frames counted from hit 3. This is why the fight has pauses. Hit 3 comes later than it could, because only then does
  crate 4 arrive inside the first window. A faster third hit loses the whole window.
- **The last crate** is brought forward. Before it, the magnet carries a musical instrument instead of a crate. Jim
  shoots it off the magnet, so the magnet leaves early and comes back sooner with the crate.
- **Hits** land on frames 3010, 3342, 3686, 3966, 4399 and 4647 of the movie.
- **Fish** land at fixed places. Jim stands where they miss. The one that does hit is taken in a jump.
- After the last hit everything runs on a fixed timer. Jim uses the time to bounce off Chuck's spring to the energy
  above, and then waits on the upper platform on the right. From there the rocket has less distance to carry him off the
  screen.
- **The shots at the end.** While he waits, Jim keeps shooting at nothing. The shell casings use up random numbers.
  Without these shots the level ends on the same frame, but everything after it gets other luck: the same inputs no
  longer even get through What the Heck?, and the good seed for Evil the Cat is lost.

## Andy Asteroids (all 7 races)

The races are autoscrollers on a fixed track, so they were calculated from the code: a model of the track and the speed
matches all seven rides exactly.

**How the speed works.** With the gas held the speed is 16. A booster sets it to 34, and then it drops by 1 every 8
frames. A crash drops it to 1 with no control for about 30 frames, a loss of about 84 frames; a booster gains about 77.
So the best ride is the one with the best set of boosters, each touched on the best frame: just after a speed step, so
that 34 lasts the longest.

**Tricks:**

- **Bump at the start (races 3 and 7).** A + Left on the first 10 frames bumps Psy-Crow and holds him back for a while,
  so he cannot take the first booster.
- **Breaking rocks with the shield (mainly races 4 and 5).** Boosters need a free block of video memory. With too many
  sprites on the screen a booster simply does not appear. Rocks broken by the shield free their memory, and the booster
  comes out.
- **Frozen booster (race 5).** Jim hits a rock and touches a booster on the same frame. The speed of 34 is then kept
  through the whole stun. It costs 10 energy.
- **Fewer than 50 orbs.** With 50 or more, an extra bonus screen of 301 frames follows.
- Being ahead of Psy-Crow at the finish by more or less does not matter.

**Results.** Each time is counted from the first frame of the ride to the finish line.

| Race | Frames | Limit from the model |
|---|---|---|
| 1 | 3698 | reached |
| 2 | 3924 | 3923, but it needs a turn Jim cannot make |
| 3 | 3755 | reached |
| 4 | 3570 | reached |
| 5 | 3430 | best found |
| 6 | 3755 | reached, except for one booster that Psy-Crow always takes |
| 7 | 3755 | reached |

**Luck for the later levels.** An orb moves the random numbers by one step. A crash moves them by about 9-12 steps: the
crash itself and every flying piece. Neither the orbs nor the steering between boosters changes the time, so the races
are the best place to choose the luck for the levels after them:

| Race | What it sets up |
|---|---|
| 1 (a small steering change) | Evil the Cat, phase 1 |
| 2 (3 orbs) | the hamster in Tube Race |
| 3 and 4 (12 orbs) | the Naked Worm skip in Level 5 |
| 5 (5 orbs) | the meteors and platforms in For Pete's Sake! |

## What the Heck?

### Slides at the start

On a slope Jim's speed grows the whole time he slides, far above 3 px/f. A jump on the slide, or holding a direction on
the pushing tiles, breaks it. So Jim lets go of the pad, slides, and leaves the slope at top speed straight into the
next shaft. This is about 28 frames faster than jumping and running down.

**Spikes as a boost.** One knock-back tile throws Jim in the direction he needs, at 6 px/f in the air: twice his running
speed. It costs 20 energy.

### Climb to the first bars

Twice Jim passes through a ceiling: he jumps so that his feet come within 14 px of the floor above, and pops up through
it. On the way he touches a spike at the wall in the middle of a jump. That costs 10 energy, and the invulnerability
carries him through the jet of fire above.

### The chain jump

This is the biggest skip of the level, about 248 frames: the whole lower path and its pit are left out.

At the right end of the bars Jim uses the one-frame jump, whips in the air and grabs a ledge far to the right.
Everything has to be right at once:

- He must fly at 3 px/f. At that speed he reaches the ledge with the last pixel; at 2 px/f he is short. So he has to
  **walk** onto the bars, and he may not re-grab them with the whip on the way.
- The helicopter must not have been left half used before. If some of its glide remains, it starts by itself in this
  jump, and he misses the ledge by 1 px.
- The jump has a window of one frame.

### Gates

- **First gate.** Jim drops from the second bars early and whips the wheel, which raises the gate. He falls onto it
  while it moves, and it throws him up the shaft twice.
- **Lawyer gate.** The gate exists only while it is near the screen, and each whip of its wheel lifts it by about 26 px.
  Jim whips the wheel early, gets past the lawyer, hops under the gate and lands on its top edge. The gate throws him up
  to the platform with the first hook, so the ledge climb there is skipped. Simply walking through under the raised gate
  would be about 24 frames slower. Without the throw he can't reach the hook from there: a search over 41,000 inputs
  without damage never got to it.

Two hooks later the exit is close. The side room is never entered.

### Exit portal

The portal appears when the camera reaches it. It checks whether Jim is standing on it only once every 48 frames. The
movie gets there 2 frames before the very first check. Then a fixed 74 frames follow.

## Evil the Cat

### Phase 1: fireballs

**How it works.** The cat throws 20 fireballs. After each one he needs at least 64 frames (30 standing, 34 aiming).
Then, every 2 frames, he rolls whether to throw: the chance is 22 in 256, or 8.6%. After a throw he continues with a
chance of 83.6%, otherwise he goes off to lick himself. With average luck each fireball would wait about 21 frames for
its roll. In the ideal case every roll succeeds at once.

**What Jim can change.** Standing idle, Jim takes random numbers himself, so the cat gets other ones. A fireball hit
does two things: it takes one number for the hurt sound, and for about 38 frames the stunned Jim takes none. So a hit at
the right moment gives the cat a different series of rolls, sometimes a much better one.

**Which seed.** The number of random calls before this fight can vary only within a narrow range, and the races and What
the Heck? bring different histories to the same few states. About a hundred different states were found to be reachable.
For most of them even a perfect fight would be too slow. The other 41 were calculated with every hit pattern up to four
hits. The best one wins clearly, and a steering change of two frames in the first asteroid race leads to it.

Frames lost against the ideal case on that seed, for all 20 fireballs together:

| Hits taken | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Frames lost | 82 | 72 | 64 | 58 | 52 |

The movie takes **four hits**. Each of them pays for itself, and the fourth still saves 6 frames. On the other reachable
seeds nothing below 58 was found. A fifth hit would leave Jim with about 2 energy by the end of Tube Race, and Snot a
Problem needs at least 10. All other fireballs he ducks under or walks away from at the left end of the room.

### Phase 2: nine lives

The cat appears nine times and dies from one hit each time. The pause before each appearance is random: 180 to 307
frames, 243.5 on average. Where he appears also depends on the random numbers.

- Between two cats Jim changes the numbers with everything he has: a shot (its casing takes a number), standing idle,
  and the frame on which he kills the cat. After a kill the two halves of the cat walk away, and they also take a number
  on every frame until they disappear.
- This was calculated gap by gap. The pauses in the movie are 181, 183, 180, 182, 182, 190, 206 and 186 frames, about 40
  to 60 less than average each time. The wait for the first cat is decided when Jim enters the room and can't be changed
  inside it.
- No hit is taken in this phase.
- **Removing a lag frame with the helicopter.** When a flaming cat and a new picture of Jim are loaded on the same
  frame, the game lags. One helicopter press changes Jim's picture, the two uploads no longer meet, and the lag frame is
  gone.
- **Last kill.** At the end the rocket pushes Jim off the screen in steps of 40 px. He stands far enough to the right to
  need one step fewer.

## Down the Tubes

### Whip glides at the start

Jim runs into a low corridor and jumps. The ceiling cuts the jump short, he starts to fall and whips. The glide carries
him along the floor at 3 px/f, and the same whip destroys the mine ahead of him. He does this twice in a row. The same
move returns at the end of Tube Race.

### Muscle cats

A muscle cat that touches Jim grabs him: 20 energy, a throw back to the left, about 80 frames lost. The whip and normal
bullets stop it for only 7 frames; only plasma kills it. There is no plasma here in time, so Jim has to pass over the
muscle cats on the bars above them.

The time is decided by when the cat has passed below. So Jim shoots the cat **before** he jumps to the bars: it comes
through earlier and he can let go earlier. A shot normally freezes Jim for 22 frames. A short hop on the next frame
cancels that.

Luring a cat off the screen so that it is deleted works too, but it is slower: it takes at least 52 frames of waiting,
and no cat costs more than 29.

### The hamster

Jim rides the hamster here and in Tube Race.

- **Switches and doors.** Each door has its own switch, and only the whip works on them.
- **Waking up.** While it sleeps, it rolls every 4 frames, with a 16.4% chance to stir. 12 frames later it checks
  whether switch 1 is on. If it is, the hamster needs 80 more frames to wake up. If not, it falls asleep again.
- **Riding.** Jim must fall onto it. It walks at 3 px/f, turns at walls, and its attack destroys the small foxes that
  would grab Jim.

**The trick:** Jim whips switch 1 from a jump on his way past, long before the usual moment. The hamster wakes up and
comes out by itself, and Jim jumps on right away instead of walking around through the cage. That is roughly 7 seconds
faster. The mine that circles the spot is whipped on the way.

The way up to this place goes over three hooks in a row.

### Bathyspheres

- The thrust has 64 directions. The speed limit is just under 3 px/f **per axis**, so a diagonal is the fastest way.
- A bump into a wall at 1 px/f or more bounces the sphere and adds a crack. At 18 cracks it breaks.
- There are 30 units of air, and one is used every 65 frames.

The first ride is also where Jim fills up on energy, from 30 to 62. It pays for the hits he takes later, up to the end
of Tube Race.

The second ride was calculated with this model. It cannot take the shortest line: it has to pick up the plasma, because
after the ride a fox waits, and only plasma kills it. Otherwise it grabs Jim. The fox is shot on the only frame that
works.

## Tube Race

### Hook, switch and hamster

- The way to switch 1 goes over a hook. 62,832 inputs were checked for an earlier grab, and none was found. After it the
  whip reaches the switch 89 frames later, because the swing and the fall after it are fixed.
- From the switch the hamster needs its 80 frames, but only if its roll succeeded exactly 12 frames before the switch.
  Three extra orbs in the second asteroid race make sure of that.
- Three mines hit Jim on the way. Dodging them costs time, so the hits are taken.

### Air-0 glitch

The long bathysphere ride is meant to have a stop at the air station. Refilling there takes about 640 frames. The movie
goes past it and runs out of air on purpose.

- When the air reaches 0, the sphere starts to implode.
- A hard bump on that frame or the next one starts the "new crack" animation instead, and the implosion is forgotten.
  This works only if the number of cracks before the bump is odd.
- Then the air stays at 0 and is never checked again. Only the cracks can still kill Jim, and that needs 18.

The air runs out on a known frame, so the whole ride is planned backwards from it: on that frame the sphere must be next
to a wall, fast enough, with an odd number of cracks. The ride in the movie has only 3 cracks.

### After the ride

Jim keeps 3 px/f with the same whip glides as at the start of Down the Tubes. The goldfish bowl appears when the camera
reaches it, and it is hit on the first possible frame.

## Snot a Problem

Three rounds of bungee against Major Mucus. Jim bounces by himself; the player controls the direction and the length of
the cord.

**How Mucus loses.** He has 10 health and loses it only by hitting the walls. Every contact with Jim throws him
sideways, 139 px in the first round, 100 in the second, 83 in the third. How far Jim's own lunge goes depends on his
vertical speed: about 8 px at the turning points and up to 198 px in the middle of the bounce. So the fight is about
hitting him at full speed, near a wall.

**Limits on the way:**

- Contacts count at most once every 5 frames. (The timer is 8, but it runs twice as fast while the two still touch.)
- Every 12th contact makes Mucus angry, and for 360 frames he can't be hurt. Each round needs at most 11 contacts.
- Jim's cord is as strong as his energy, and with less than 10 it breaks. He comes here with only 12, because the levels
  before spent it. A wall costs 10, so he can't touch a wall even once in three rounds.

**Why Jim holds Down.** It makes his cord longer, so for the last hit he is below Mucus. If he hits from above, Mucus
falls 13 frames later. If the falling Mucus touches Jim once more, that costs another 7 to 14.

**Why a faster kill does not help here.** The round doesn't end with the kill. The dead Mucus first has to fall past a
certain height, and he hangs on the same bouncing cord, so the fall starts in one swing or in the next. This was tested
by setting his health to zero on every possible frame:

| Kill, frames after the start of the round | Mucus passes the end height |
|---|---|
| up to 24 | 220 |
| 40 | 229 |
| 80 | 242 |
| from about 104 on | 247 |

The movie kills him on frames 142, 192 and 181 of the three rounds. All three land on 247. To gain even one frame, he
would have to die before about frame 104.

Every wall hit needs a new contact, so after the first wall hit the other nine take at least 9 x 5 = 45 frames. That
means the first one would have to come before about frame 60. But Mucus stands still until frame 29, starts in the
middle, and Jim has to reach him first. In the movie the first wall hit of round 1 comes on frame 78. In rounds 2 and 3
a contact throws Mucus less far, and the earliest first hits the search found were on frames 124 and 91. So this is a
search result and not a strict proof, but it misses the earlier fall by a wide margin.

After that a fixed 76 frames follow in rounds 1 and 2, and 141 in round 3.

## Level 5

### Escalator

One of the hardest places in the game. The escalator pushes Jim to the right and down. There is a switch that makes it
carry him up instead, but it is far away. The movie leaves the switch alone and climbs against the push, in a zigzag:

1. At the bottom Jim touches the slope and jumps back to the left on the very next frame. The belt has no time to move
   him.
2. He lands further up and runs. The belt slows him down, and at the moment it stops him he jumps again.
3. The push of the belt stays with him in the air: he holds Left and still flies to the right at first. So on the way he
   presses the helicopter for **one frame**. That cancels the push, and he flies to the left at full speed, further up
   the slope.
4. The same run, jump and helicopter once more, and he is at the top.

More than a million variants of this climb were tried. From the top Jim jumps to the platform above, grabs its edge and
climbs up. Two flying enemies are in the way, one before the escalator and one near its top. Jim whips both in the
middle of a jump, so he doesn't lose any time on them.

### Jump to the cage

Jim grabs the hook in front of the cage and holds the jump button during the swing. On the first frame the game allows
after the release he makes a full jump in mid-air, and it carries him directly up to the floor where the cage waits. One
more jump over a pipe, and he is there.

Even the running animation counts here. Jim's hitbox reaches between 7 and 20 px ahead of him depending on the step of
his run. His steps are timed so that the widest one falls on the frame when he arrives, and the cage starts one frame
sooner. This is the first frame possible.

### Cage

Jim stands in a round cage that carries him through the level while enemies attack it from all sides. The ride takes a
fixed 5564 frames. It can't be made faster, only slower: by lag or by losing. The enemies appear at known places, so Jim
aims at those. The ride has no lag. On the way he collects energy, from 12 at the start to 99, and the single hit at the
very end costs no time.

### Naked Worm

In this part grabbers pull Jim out of his suit and throw him. Without the suit he is slow and can't fight, and the suit
moves on by itself, so he has to get back into it. This happens twice. The first time the grabbers pass him along for a
fixed time, and he drops back into the suit on the way. The second time is the skip below.

**The CONTINUE platform.** Back in the suit, Jim jumps to the platform with CONTINUE and whips in the jump. The whip
keeps him about 4 px higher at the top. He lands on top instead of climbing the edge, which is 29 frames faster.

**The skip in the middle.** The suit has fallen to a place that Jim normally reaches only by a long detour. The idea is
to let a grabber throw him, and to stop exactly above the suit:

1. A flyer follows Jim. He jumps, whips, and lets go of the pad for about ten frames in the air. The flyer catches him,
   and the whip kills it at almost the same moment. Jim is now invulnerable for 75 frames, and the flyer bursts into
   small worms that jump at him with random speeds.
2. The grabber takes him and throws him. While he is invulnerable the worms do nothing.
3. The invulnerability ends shortly before he lands. A worm hits him right at the landing, and the hit takes away all
   the speed of the throw. Without it he would slide on to the next grabber.
4. He jumps on the frame of the hit, which cancels the stun, and drops back to the left, straight into the suit.

Everything depends on where the random worms are at the landing. For one fixed input, only about 3 seeds in 1000 work.
The right one is prepared with 12 orbs in asteroid races 3 and 4. The movie is 18 frames slower here than the
theoretical best with a perfect seed. That seed can't be reached: the generator has about 4.3 billion states, and what
Jim does before this point can bring only a tiny part of them.

**The skip at the end.** The exit is on top of two bridges, and below them hangs a long row of bars. Normally Jim goes
along the whole row to its left end and jumps up from there, because anywhere else on the bars the jump button just lets
go.

The row has a right end too, and there a normal jump is also possible:

1. Jim jumps left from the conveyor belt and catches the very last cell at the right end.
2. On the next frame he jumps, a full jump.
3. At the top he whips, which holds him up just long enough, and then presses the helicopter once.
4. He turns around for one frame to face the ledge and grabs the edge of the second bridge.

This skips most of the platforming at the end of this part of the level.

### Rest of the level, up to the boss

- After a fixed arrival Jim runs, drops with edge jumps, and avoids standing on the conveyor belts: he crosses them in
  hops.
- Uphill he jumps, because walking up a slope is only 2 px/f.
- Hits from the hopping brains are taken in jumps.
- The long row of bars in front of the arena is crossed with whip re-grabs. There are creatures right under it, so he
  can let go only in the gaps between them. One bite is taken.

### Boss, phase 1

Bullets, plasma and the whip don't take any health from this boss. The only thing that hurts him is the bomb that falls
out of the hatch in the ceiling when Jim whips it. He needs five bombs.

- **Getting him under the hatch.** The fight begins with a roar of 161 frames, and at its beginning he turns to face
  Jim. Jim is on his right side at that moment and only then runs back to the hatch. This way the boss turns and walks
  under the hatch 6 frames sooner.
- **First bomb.** A bomb takes about 30 frames to fall. It is released while the boss is still walking, and hits as soon
  as he is below.
- **Bombs 2 to 5.** After a hit he is stunned and can't be hurt for 44 frames. Each following bomb is already falling
  during the stun and lands on the frame it ends. The hits are on frames 56247, 56291, 56335, 56379 and 56423 of the
  movie: 44 frames apart each time, the minimum.
- Jim does not shoot. The bullets would only add lag.

## Chicken Fly

The boss needs 20 hits. After each hit he can't be hurt for 60 frames, so two hits are at least 60 frames apart. The
fastest fight is therefore the first hit as early as possible, then 19 times 60 frames.

- **First hit:** 76 frames after the start, with the whip, the earliest found. All later hits are single shots.
- **The other 19:** one gap of 61 frames, and 18 gaps of exactly 60. The whole fight is one frame over the minimum of
  1140.
- **After the last hit** a counter goes from 37 to 0, one step every 8 frames.

**How to be there every 60 frames.** The boss always flies towards Jim. A hit works only if he is 30 to 79 px below Jim
and at least 40 px to the side, with Jim facing him. So Jim flies away and up, turns around, hits, and crosses over him
to the other side.

## For Pete's Sake!

### Peter stays in the hole

The rule of the level is to bring Peter the dog home. The movie leaves him behind.

- At the first hole a tentacle catches Peter. The animation of the **hole** then turns him into the monster about 200
  frames later.
- The hole is an ordinary object. When it goes off the screen, it is deleted.
- If it is deleted on the very frame when Peter falls in, its animation never runs. Nobody turns Peter into a monster.
  He stays hidden for the rest of the level.

This works on **one frame**: one frame earlier the hole is already gone and Peter walks over it, one frame later he
becomes a monster. One whip at the start makes him jump, so he reaches the hole at a known time. Jim then has to be
exactly far enough ahead for the hole to leave the screen on that frame. He sets this with his first jump: it starts
from standing, so he moves at 2 px/f for a while. From there on he runs at full speed and never waits. After that he
goes to the exit alone.

### Tentacles

A tentacle hurts only when it is open. It opens about 52 frames after it appears, and at full speed Jim is there after
about 41. So it could never touch him, but there is a bug: a new object doesn't clear one byte of its memory slot, and
this byte says "open" or "closed". Until the tentacle has really opened, it uses what the object **before it in the same
slot** has left there. So the objects of the level influence each other:

| What was in the slot before | The new tentacle |
|---|---|
| a lift | harmless |
| a tentacle that Jim whipped | harmless |
| a tentacle that stayed open | hurts at once |
| a see-saw | depends on its last tilt |

So Jim whips one tentacle just as he passes it, and by that he can run straight through the next one that gets its slot.
Those that would follow a lift he simply runs through. Those that follow a see-saw or an open tentacle he jumps over.
None of them touches him.

### Saucers

The flying saucers that grab Jim cost 20 energy and about 190 frames. They can take him only when he is on the ground.
There can be three of them at most. Jim knocks them away with the whip in passing, or he is in the air when they arrive.

### Meteor showers

There are six invisible columns in the level that start a shower. A shower grows for several hundred frames: first small
meteors that do nothing, then medium ones (5 energy), then big ones (10). A meteor doesn't stop Jim, it only costs
energy. But a shower fills the screen with objects, which costs lag and hides platforms (see below).

A column does nothing if a shower is still running. So of six columns only three start one:

| Column | What happens |
|---|---|
| 1 | starts a shower |
| 2 | Jim crosses it while the first shower is still running: nothing |
| 3 | Jim flies **over** it, together with the pit in front of it: no shower |
| 4 | starts a shower |
| 5 | Jim crosses it while that shower is still running: nothing |
| 6 | starts a shower; it is too tall to jump over |

Just before the third column are a machine that knocks Jim back and a pit with a spring lift. One air whip hits the
machine three times and destroys it. Jim lands on the lift while it is still up, jumps again at once, and the helicopter
carries him over the wall and over the column.

### The pit at the end

This is the worst place for luck. In the last shower the meteors and their debris fill the video memory. A lift needs 17
blocks in one piece, a see-saw 9. If they are not free when the platform should come onto the screen, **the platform
does not appear**. In real-time runs one of the last three platforms is often missing.

- **Luck.** Two orbs lie on the best line of asteroid race 5 anyway. With only those, Jim dies in this level. Of 40
  neighbouring states that were tested, seven let him survive the first shower and also keep the platforms he needs. The
  nearest one is three more orbs away, so the movie takes five.
- **Route.** Jim makes a short hop on the spring lift, and it throws him about 65 px higher than a normal jump. The
  helicopter then carries him over the first see-saw directly to the second. So one platform fewer has to exist.

Apart from these places Jim runs at exactly 3 px/f. His energy falls to 9 in the first shower. There is enough energy to
pick up after it, so the later showers are safe.

## Intestinal Distress

### On the way up

- **Fish.** Jim passes the first fish with the helicopter, without a hit.
- **Bars.** The first long row is crossed with whip re-grabs: 10 frames of falling, whip, 6 frames of hanging, again.
  This is about 24 frames faster than hand over hand.
- **Tubes.** A tube lifts Jim at a fixed speed of about 9 px/f and throws him out at the top. Nothing changes that, so
  all that counts is to get into it as early as possible, once with a jump into the lower end.
- **Hook and jump, near the end.** The last hook throws Jim onto the end of a short rope. There a normal jump is
  possible, and with the helicopter it carries him over the spikes to the next chain. The other way goes across the
  spikes, costs 20 energy and is 6 frames slower.

### Rolling balls and mines

A new ball appears every 128 frames, always on the same frames and at fixed places depending on how high Jim is. Luck
plays no part in it. A ball is removed when Jim is 100 px above it. So which balls he meets depends only on when he gets
to each height.

- A ball takes 13 energy, a mine 10. In one place Jim flies into the **mine on purpose**: during the 75 frames of
  invulnerability that follow, he runs through a ball that would have hit him.
- A mine can also help directly: the whip on a floating mine lifts Jim a little and lengthens his jump.
- Two balls are not dodged. For one of them a way around was found, but it costs 6 frames.

### Doc Duodenum

He has 20 health, and a plasma shot takes 10. Two shots bring him to 0, the third kills him.

- **Timer.** After a hit he can't be hurt until he has come down to the ground and started his next move. So it matters
  whether he is hit on the ground or in the air, and how high.
- The first hit comes 5 frames after he appears. 35 frames later he can be hit again, in the middle of his jump.
- **The second shot waits.** If it hits soon after that, he is still high up, with the whole fall ahead of him, and
  needs 61 frames until he can be hit again. In the movie the shot comes later, when he is on the way down, and then he
  needs only 39. So with the later second shot the third one, the kill, comes about 8 frames **sooner**.
- His jumps have random length, so the shots are aimed for the seed the movie arrives with. The kill is on the first
  frame that this timer allows.
- Jim stands to the right at the last shot. The rocket at the end then needs fewer steps to take him off the screen.

## Buttville

### Helicopter shaft

Jim falls down a long shaft with thorns on the walls. The thorns throw him back and slow the fall to 2 px/f, while a
free fall is about 7.5. The movie doesn't touch a single one. Where the shaft runs diagonally, a straight fall would end
on the wall, so there he glides: with the helicopter he falls at only 3-5 px/f and has the time to move sideways at 3
px/f. The line through the shaft is a balance between the two, with four short glides.

### Through the ceiling

At the beginning of the main part there is a chain below a ceiling. Jim jumps from its **left** end, his feet come close
to the floor above, and the game pulls him up through it. The hooks are right there. The same is possible at the right
end, but it is 18 frames slower.

### Down, over, and past the slugs

- On the long drop Jim falls close along the wall, then under the ledge. A short press of the helicopter on the way
  shortens the fall timer, so there is no hard landing and he can jump again at once.
- **Slugs.** They all strike with their tongues at the same time, from one shared clock of 124 frames that never depends
  on Jim. So a slug can be passed only at certain times, and every frame gained before it can be lost there. The faster
  way through the ceiling brings Jim past in time, without a hit.
- Tentacles release small flying critters that home in on him. One of them hits him on the first hook, where it costs no
  time.
- **Thorns as a way up.** In several places Jim touches the thorns on purpose. They throw him up, and he gets to the
  next hook or ball without a detour. This costs 40 energy, but while he is invulnerable he can bounce a second time for
  free. The movie does that twice.
- He hops across the hanging balls and lands on top of them instead of climbing their edges.

### Energy for the death

The movie needs to die at a certain moment, so energy is planned over the whole level: three thorn hits of 40 and the
energy atoms between them. Jim arrives at the last thorns with **32**.

- At 0 energy Jim freezes where he is. With 30 this would happen 2 frames earlier, at x 6078, and the shot at the guard
  hits only from x 6081.
- With more energy he would live longer, and each extra point costs one more frame.

### The death on purpose

The end of the level normally looks like this: kill the guard on the right, which opens a passage, walk all the way back
through it to the left, and kill the queen.

1. On the way right Jim touches the CONTINUE that lies near the queen, and does not touch the next one.
2. He falls straight into the thorns in front of the guard. This hit takes 40, more than he has. The energy goes down by
   1 per frame, so he has 32 frames left to live.
3. The thorns throw him up. His energy reaches 0 exactly as he arrives above the guard. He can't move any more, but he
   can still shoot: straight down, with plasma. The guard loses 10 per frame and is dead a few frames later, before the
   death screen comes.
4. The game remembers that the guard is dead. It brings Jim back at the CONTINUE with full energy, next to the queen.

The death screen takes 264 frames, and that can't be changed. It is still much faster: from the guard to the queen it is
about 440 frames in total, while the best way found through the lower corridor takes 736.

Before the thorns there is one more detail. The guard appears as soon as the camera comes low enough. A shallow jump
between two of the balls keeps the camera up, so the guard is not in the way too early.

### The queen

She has no health: one whip hit kills her. She appears when the camera reaches her and acts only on every second frame.
Jim walks off the upper platform and holds the jump button, so that he jumps again on the frame he lands and does not
have to walk on the lower one. He hits her as soon as she can be hit. The rest of the game is a timer.
