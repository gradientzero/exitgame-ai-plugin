# Look and feel: make it a game, not a web page

Players judge a game in the first ten seconds. A game that works but looks like a form (a
title, a text, an input box and a button on a plain colour) feels like homework. Aim for a place
the player wants to explore: a picture of the room, things that move, sounds, and a reaction to
every tap.

## The bar

A finished game has all of these. Check them before you upload.

1. **Every scene is a place.** A full background picture (library first, `library.md`), not a
   colour or a gradient. The puzzle lives *in* the picture: on the chalkboard, the safe, the
   screen, the old map, not in a box below it.
2. **Things to touch.** The objects of the puzzle are pictures on the background (cut-outs from
   the library), placed where they belong and clickable. A tap opens a close-up, picks the thing
   up, or makes it move.
3. **One look.** One drawing style for all pictures, one colour palette taken from the pictures,
   one or two fonts that match the setting (bundle them as `woff2` in `assets/`, with their
   licence; no web font services). Buttons and panels look like part of that world (wood,
   metal, paper, glass), not like browser defaults.
4. **It moves.** Something lives in every scene: light flickers, dust floats, water shimmers,
   a character breathes. Scene changes fade, slide or zoom; they never just swap.
5. **It answers.** Every tap shows that it was felt (press, glow, wobble, sound). A right answer
   is a small event (the lock clicks open, light floods in, particles burst); a wrong answer
   shakes or buzzes, and the game text says what is wrong. The end is the biggest moment.
6. **It sounds.** Short sounds for taps, right, wrong and opening, a quiet loop of room sound
   or music. A sound on/off button, always visible. Sound starts only after the first tap
   (browsers block it before).
7. **It plays with things.** Most puzzles are solved by handling objects in the scene, not
   only by typing an answer: drag, place, combine, weigh, pour, light, use a tool. Put weights
   on a balance and watch it tip; strike steel on flint, carry the flame to the candle, and the
   room gets light. Things act like real things (weight, swing, snap, heat), the gesture copies
   the real action, and a wrong action shows its real result instead of a lock. One action can
   lead to the next (fire → candle → light → hidden writing). An input box is fine for a code
   at a lock, not as the whole puzzle. Patterns: see "Hands-on puzzles" in `SKILL.md`.
8. **Story through pictures.** A character or narrator with a picture, an intro that sets the
   scene (a few pictures with text, or a film), and an ending that pays the story off.

Plain screens are fine for a menu or a short message, not for a scene with a puzzle.

## How (all work offline and on an iPad)

- **Stage:** one fixed stage in the manifest `aspect` (4:3: for example 1280 × 960), scaled to
  fit the screen with CSS `transform: scale()` or `aspect-ratio` plus `object-fit`. Place things
  in stage units, so they stay on the right spot of the background at every screen size.
- **Layers:** background picture, then objects (absolute positions in percent of the stage),
  then effects, then the panel for texts and inputs. Give objects
  `filter: drop-shadow(...)` so they sit in the picture. A hit area may be bigger than the
  picture (at least 48 px).
- **Motion with CSS first:** `@keyframes` for idle motion (float, flicker, sway, glow),
  `transition` for state changes, `transform` and `opacity` only (smooth on an iPad).
  `mix-blend-mode: screen` or `overlay` for light beams, glow and fog over the background.
- **Particles and light:** a `<canvas>` with `requestAnimationFrame` for sparks, dust, stars,
  bubbles, snow, confetti. Keep it to a few hundred particles. Stop the loop when the scene is
  hidden.
- **Transitions:** fade to black, a slide in the walking direction, or a zoom into the thing
  the player tapped. 300–800 ms.
- **Sound:** files in `assets/` (`mp3`, `m4a`, `ogg`) loaded with `game.asset()`, played with
  `<audio>` or the Web Audio API (`AudioContext`, unlock it in the first tap). No sound files?
  Web Audio can make clicks, chimes, buzzes and drones from oscillators.
- **Film:** an `mp4` intro or ending (`<video>` with `src` from `game.asset()`, `playsinline`,
  subtitles as `.vtt` in the game's languages).
- **Respect the player:** honour `prefers-reduced-motion` (less motion, no flashing), keep text
  readable on pictures (a panel, a shadow, enough contrast), never put text or numbers into a
  picture (the game writes them, so they can be translated).

## Look at it

Before you upload, take a screenshot of every scene at the manifest `aspect` and look at it as a
pupil would. Ask: would I want to play this? Does it look like one game? Is the puzzle in the
picture, and do I solve it with my hands? If a scene is still a plain box, it is not done.
