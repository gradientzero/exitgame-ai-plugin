# Look and feel: how to build it

What a game shows, how it moves and sounds, and how it answers the player is set by the rules of
the skill `make-game` (`anlagen/GEMEINSAME-VORGABEN.md`: "Bilder und Figuren", "Ton und
Bewegung") and the choices of the game (`GAME.md` or storyboard). This file says how to build it
so it runs smoothly, offline and on an iPad.

## How (all work offline and on an iPad)

- **Stage:** one fixed stage in the manifest `aspect` (4:3: for example 1280 × 960), scaled to
  fit the screen with CSS `transform: scale()` or `aspect-ratio` plus `object-fit`. Place things
  in stage units, so they stay on the right spot of the background at every screen size.
- **Layers:** background picture, then objects (absolute positions in percent of the stage),
  then effects, then the panel for texts and inputs. Give objects
  `filter: drop-shadow(...)` so they sit in the picture. A hit area may be bigger than the
  picture (at least the tap size of the rules: 1 × 1 cm on the smallest iPad).
- **Motion with CSS first:** `@keyframes` for idle motion of mood things (float, flicker, sway, glow; never on a
  puzzle or a tap target, that would be a hint),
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

## Drawing your own

When the game draws its own pictures (no library, no generator, or the choice "Gezeichneter
Stil"), it can still look like a game, not like clip art:
- **One style for everything:** pick one (flat with soft shadows, paper cut-out, ink and wash,
  low-poly, pixel art, silhouettes against a lit sky) and keep it in every scene and thing.
- **One palette** of 5–7 colours plus a light and a dark tone; warm light against cool shadow.
- **Depth:** background, middle and front layers; things far away lighter and less saturated;
  a soft shadow under every thing that stands on something.
- **Light:** gradients for light falling in (window, lamp, torch), a glow layer with
  `mix-blend-mode: screen`, a vignette at the edges. Light makes most of the mood.
- **Material:** wood grain, stone, metal shine and paper with a few strokes or an SVG
  `feTurbulence` texture, not flat fills.
- **Shapes:** simple, readable silhouettes; rounded, slightly irregular edges look made by hand.
- **Reuse:** draw each thing once as an SVG `<symbol>` and use it in every view, so room and
  close-up show the same thing.
- Look at every scene as a screenshot and fix what looks empty, flat or out of style.

