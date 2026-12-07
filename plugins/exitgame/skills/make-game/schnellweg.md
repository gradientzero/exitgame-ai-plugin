# Quick path: a good game in one session

The quick path of the skill `make-game`: a new game in one session, without a team, a test page
or review rounds. The rules are the same as on the full path: `anlagen/GEMEINSAME-VORGABEN.md`
and `anlagen/ENTSCHEIDUNGEN.md` (German), changed only by the choices of the game ("Wahlen je
Spiel" in `SKILL.md`). The person who asks for the game (the client) decides what a team would
decide on the full path. Talk to the client in their language.

Files named here that live in other skills: the pattern catalogue
`escape-game-interaktion/anhang-muster.md`, the motion examples in
`escape-game-bau-frei/beispiele/` and `escape-game-bau-frei/anhang-bewegung.md`. In a
single-skill pack they lie next to this file, or are missing; then go on without them.

## Steps

1. **Ask** what you do not know yet, in one short message with a default for each: topic and
   subject, age or class, language(s), play time (at most 60 min; 15–30 is a good quick game),
   world and drawing style, hint form and whether the last hint shows the solution, and the
   choices "Erzähltexte" (default: no) and "Gezeichneter Stil" (default: no when the library
   or a generator is there, yes when neither is). "Decide yourself" is a valid
   answer.
2. **Plan** into `GAME.md`, short:
   - the frame (who we are, what we want) and per room: what the player sees, the puzzle, **the
     action with things that solves it** (pattern from the catalogue, see "Hands-on puzzles"),
     the answer, the wrong paths and what the world shows for each, and the hints (graded:
     from a nudge to the method to a step just before the answer, then the solution if the
     client chose it; subject puzzles up to 5 levels, search-and-combine puzzles 3; skill
     `escape-game-hilfen` for the details);
   - per room one or two mood things (moving, never on a puzzle) and per solution its big
     moment;
   - the choices of step 1, and where each picture comes from.
   Check the plan: no dead end in any order, guessing at least twice as slow as thinking, at
   most 4 things carried at once, every clue in the game, subject content correct (compute it).
   Show the plan to the client in a few lines and go on when they agree.
3. **Pictures:** one drawing style from the platform library (skill `game-kit`: `library.md`,
   `media.md`), a generator only if one is connected and the client wants it. Neither there, or
   the client chose "Gezeichneter Stil": make all pictures yourself in one style, with care
   (`look-and-feel.md`, "Drawing your own"); say once that the library would look richer and
   that it comes with the connection to the platform. Backgrounds per
   scene, things the player handles as cut-outs. No text or numbers in pictures.
4. **Build** with the skill `game-kit` (template, format, SDK). Game logic in one file apart
   from the screen code. Interactions as planned, with the physics and motion of the examples.
5. **Check:** game doctor without errors and warnings, `tests/playthrough.json` wins the game,
   screenshots of every scene, also from the middle of each motion. Hold it against "The bar"
   below and fix what fails.
6. **Fresh eyes** (if you can start a sub-agent): one agent that did not build the game plays
   it as a pupil in the preview and reports what is unclear, fiddly, guessable or dull. Fix it.
7. **Upload** with the skill `publish-game` (or hand over the zip) and give the client the link.

## The bar

A finished game has all of these.

1. **Every scene is a place.** A full background picture, not a colour or a gradient. The
   puzzle lives in the picture (on the chalkboard, the safe, the old map), not in a box below.
2. **It plays with things.** Most puzzles are solved by handling objects in the scene, not only
   by typing an answer: drag, place, combine, weigh, pour, light, use a tool. Put weights on a
   balance and watch it tip; strike steel on flint, carry the flame to the candle, and the room
   gets light. An input box is fine for a code at a lock, not as the whole puzzle.
3. **One look.** One drawing style, one palette from the pictures, one or two fonts that fit the
   world (bundled in `assets/`). Everything in the picture belongs to the world; plain flat
   surfaces only in the control bar.
4. **It lives.** One or two mood things per scene move (a torch flickers, dust floats, steam
   rises, a cat breathes). They never sit on a puzzle or a tap target and never blink: nothing
   moves or glows by itself on a puzzle, that would be a hint. Scene changes are short (under
   1 s) and fade, slide or zoom.
5. **It answers.** Every action gets an answer at once from the world, as the real thing would
   do it: the pan sinks and swings out, the weight clicks into place. A solution is a big
   moment (the lock springs open, light floods in, sparks) of at most about 3 s; the more
   important, the bigger. A wrong action shows its real result (the potion turns murky, the
   stone slides back, the door rattles) and a sound. Without the choice "Erzähltexte" no text
   says what happened; with it, a short narrator line may.
6. **It sounds.** Short sounds for actions, right, wrong and opening, a quiet room sound or
   music, a sound on/off button that is always there. Sound starts after the first tap. The game
   stays solvable without sound.
7. **Story.** A frame that is clear at first reading, a short intro, an ending that pays the
   story off and says how long it took. Characters with a picture; a helping character speaks
   only when asked.

## Hands-on puzzles

The best puzzles are actions with things, not forms. Plan each puzzle as something the player
does in the scene, and only then the answer it checks.

- **Action over form.** Prefer drag, place, set, measure, combine, pour, light, use a tool. In
  science, the experiment is done for real: pour together, heat, read the instrument.
- **Real behaviour.** A balance tips by the lever law and swings out; fire spreads to what it
  touches; a liquid rises. Realism serves the play: when it gets fiddly, clarity wins (piles of
  equal portions to tap instead of free pouring).
- **Chains.** One result opens the next action (light the candle → the dark corner shows a
  note). The effect happens where its cause is, at the moment of the cause.
- **Gesture copies the real action.** Swipe the steel over the flint; tip the cup over the pot.
  Allow both natural directions (key to lock, lock to key).
- **One action, one visible result.** A tap moves one portion you see fly; tapping it again
  puts it back. What is used up or spoilt (herb into the pot) goes only by dragging.
- **Nothing from nowhere.** A thing may be hidden (in a drawer, under a lid) and found by an
  action; it never just appears.
- **Easy on a tablet.** A dragged thing floats about 1 cm above the finger; drop zones are
  bigger than the picture; targets at least 1 × 1 cm on the smallest iPad.

Pattern catalogue (balance, portions, book, holding a thing in place, taking along, fitting
parts, tool, opening, pouring, moving target, mirror and magnifier): `anhang-muster.md` of the
skill `escape-game-interaktion`. Example of a game built this way: "Gegentrank" (balance with
weights and herb portions, fire from flint and steel, the lantern that lights the stairs).
