---
name: game-kit
description: "Technical kit for code games of the Exit-Game Editor: package format, game SDK, template, game doctor (check), local preview, platform library and media. Used by the skill make-game, which is where every new game or change starts. Use directly only for a purely technical task: check a game with the doctor, start the preview, fix a doctor or upload report."
user-invocable: false
---

# Game kit: the technical side of a code game

A code game is a folder of static files (HTML, JS, CSS, media) plus a few JSON files. The
platform runs it in a sandboxed frame and talks to it through the game SDK. You need Node 22 or
newer. You do not need an account until you upload.

This skill holds only the technique. **What a game is and how it looks and plays** (puzzles,
interactions, hints, feedback, pictures, motion, sound) comes from the skill `make-game`: start
there for a new game or a change. Its rules are in `make-game/anlagen/GEMEINSAME-VORGABEN.md`;
the choices for one game are in its `GAME.md` (quick path) or storyboard (full path).

Files of this skill. `<skill-dir>` is the folder that holds this `SKILL.md` (in Claude Code:
`${CLAUDE_SKILL_DIR}`). Use its full path in commands, since you run them from the game folder.

- `<skill-dir>/code-game-format.md`: the package format (folder,
  `manifest.json`, `meta.json`, texts, `content.json`, `puzzles.json`, `tests/playthrough.json`,
  statistics events, limits, offline rule). Read it before you write a file.
- `<skill-dir>/game-sdk.md`: the game SDK API (`connect`, `t`,
  `saveState`, `puzzle.attempt`, hints, `track`, `finish`). It is written for code scenes; in a code game
  the texts come from `texts/<lang>.json`, and `scene.goto` and variables are for code scenes only.
- `<skill-dir>/media.md`: where pictures, sounds and films come from
  (the platform library first, then a generator the user connected).
- `<skill-dir>/library.md`: what the platform library holds (drawing
  styles, themes, counts) and how to pick from it.
- `<skill-dir>/look-and-feel.md`: how to build stage, layers, motion, effects, transitions and
  sound so they run smoothly offline and on an iPad.
- `<skill-dir>/template/`: a small game that passes every check. Start from it.
- `<skill-dir>/tools/doctor.mjs`: the game doctor.
- `<skill-dir>/tools/preview.mjs`: the local preview.

## Steps

1. **Start.** New game: copy the template into a new folder (`cp -R
   "<skill-dir>/template" <game-folder>`). Existing game: work in its folder, read its
   `GAME.md` and `AGENTS.md` first.
2. **Plan:** the plan comes from `make-game` (scenes, puzzles, interactions, look). Write
   it into `GAME.md`.
3. **Write the game.** Keep the house rules of the format: player texts only in
   `texts/<lang>.json`, teacher values in `content.json`, answers only in `puzzles.json`, code in
   `src/` (one file per scene), media in `assets/` loaded with `game.asset(path)` (where to get them: `media.md`). No files from
   other sites. Build what the plan says, by the rules of `make-game`
   (`anlagen/GEMEINSAME-VORGABEN.md`); `look-and-feel.md` says how. For statistics beyond puzzles, hints and the finish (counted without code),
   declare events in `manifest.json` `events` and send them with `game.track(name, data)`.
   **Poster:** replace the template's placeholder `assets/poster.svg` with a picture of this
   game (its setting, mood and title) in the manifest `aspect` (1200×900 for 4:3). Teachers
   pick games by it on the game card and the start page. A picture from the library or the game's own
   pictures (`webp`, `png`, `jpg`), or an SVG. No answer in it. Keep `poster` in `manifest.json` pointing at it.
   **Scenes:** keep the current scene in the saved state (for example `state.scene`) and call
   `saveState()` before you show a scene. At the start, open the scene from `game.loadState()`,
   or the first scene when there is none (the template's `goTo` in `src/main.js` does this).
   A "Continue?" and the AI studio's scene jump both start the game this way.
4. **Playthrough.** Write `tests/playthrough.json` with the game: the steps that play the whole
   game (fill each puzzle's `answer`, click, `expectFinished`), with `{ "scene": "<sceneId>" }`
   right after a `waitFor` on something each scene shows. Every manifest scene gets a marker:
   the platform keeps the game state there, so the AI studio can start the game in that scene.
   Keep it up to date when the game changes.
5. **Check** with the game doctor. It checks the same way the upload does:

   ```bash
   node "<skill-dir>/tools/doctor.mjs" <game-folder>
   ```

   The first line names the doctor version (for example `game-doctor 1.0.0`); `--json` gives
   `{ version, ok, findings }`. The doctor knows the package format of that version. Fix every
   `error` (the upload refuses the package) and every `warning` (a platform feature does not
   work). Fix `tip`s when cheap. Run it again until it says `ready to upload`.
6. **Preview** on your computer, without an account and without a connection:

   ```bash
   node "<skill-dir>/tools/preview.mjs" <game-folder> --port 0
   ```

   It runs the doctor, then prints the URL (only your computer can open it). Answers are checked
   against `puzzles.json` like on the platform. Puzzle attempts, events and the finish show in
   the terminal. `GET /__preview/status` gives the puzzle states; `finished: true` means the
   game can be won. Restart the preview after you change `puzzles.json`, texts or `content.json`.
   `--playthrough` plays `tests/playthrough.json` headless and prints `PASS`/`FAIL` per step
   (needs Playwright on this computer: exit code 3 means no browser; then skip it, the platform
   plays the file after the upload).
7. **Upload** when the doctor has no errors. With the plugin's MCP server: use the skill
   `publish-game`. Without it: zip the folder contents (files at the zip root) and upload the zip
   on the game's page on the platform.

## Look before you upload

Take a screenshot of every scene at the manifest `aspect` and look at each one, also from the
middle of a motion. Play it at that `aspect` with touch (iPad) and mouse. Check it against the
rules of `make-game` and the choices in `GAME.md`. Fix what does not hold.

## Rules

- Never write a plain answer into a served file (HTML, JS, CSS, JSON, TXT, SVG). Only
  `puzzles.json` holds answers.
- The game must work offline after it loaded: load media with `game.asset(path)`. Put the URL
  directly into `src` of `img`, `audio` and `video`. `fetch()` of such a URL may fail on the
  platform until its security rules allow it; prefer `src`.
- Talk to the platform only through the SDK (`/vendor/game-sdk/game-sdk.js`).
- Read aloud or voice input (`game.speech.say()` / `game.speech.listen()`): add
  `"features": ["speech"]` to `manifest.json`, or both calls fail with `unsupported`. Always offer
  a typed answer or a button too.
- AI characters (`characters.json`, `game.ai.chat()`): players can talk a character into
  repeating its instructions. Never put an answer, a code or any other secret there; let the
  character give hints and check answers with `game.puzzle.attempt()`.
- Keep the game logic (state, which puzzle opens what) in one file apart from the screen code,
  so a script can check that the game can be won.
- Make it work with touch and mouse, no hover-only controls. Sizes on the smallest iPad: tap
  targets at least 1 × 1 cm, puzzle inputs and keys 1.5 cm, 2 mm between targets
  (`GEMEINSAME-VORGABEN.md`, "Bildschirm und Bedienung" 2).
- Honour `prefers-reduced-motion` (less motion, no flashing).
- Give every element a teacher may want to change (titles, buttons, pictures, inputs) a unique
  `data-id` (or `id`): the platform's AI studio picks elements by it.
