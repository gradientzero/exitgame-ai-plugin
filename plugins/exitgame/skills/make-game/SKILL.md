---
name: make-game
description: Make or change a code game for the Exit-Game Editor (a game of your own HTML/JS, uploaded as a zip), check it with the game doctor and play it in the local preview. Use when the user asks to build, change, fix, check or preview an exit game, escape room or code game for the Exit-Game Editor.
---

# Make a code game

A code game is a folder of static files (HTML, JS, CSS, media) plus a few JSON files. The
platform runs it in a sandboxed frame and talks to it through the game SDK. You need Node 22 or
newer. You do not need an account until you upload.

Files of this skill (`${CLAUDE_PLUGIN_ROOT}` is the folder that holds them):

- `${CLAUDE_PLUGIN_ROOT}/skills/make-game/code-game-format.md`: the package format (folder,
  `manifest.json`, `meta.json`, texts, `content.json`, `puzzles.json`, `tests/playthrough.json`,
  statistics events, limits, offline rule). Read it before you write a file.
- `${CLAUDE_PLUGIN_ROOT}/skills/make-game/game-sdk.md`: the game SDK API (`connect`, `t`,
  `saveState`, `puzzle.attempt`, hints, `track`, `finish`). It is written for code scenes; in a code game
  the texts come from `texts/<lang>.json`, and `scene.goto` and variables are for code scenes only.
- `${CLAUDE_PLUGIN_ROOT}/skills/make-game/media.md`: where pictures, sounds and films come from
  (the platform library first, then a generator the user connected, or drawn by you).
- `${CLAUDE_PLUGIN_ROOT}/skills/make-game/library.md`: what the platform library holds (drawing
  styles, themes, counts) and how to pick from it. Read it before you plan the look.
- `${CLAUDE_PLUGIN_ROOT}/skills/make-game/look-and-feel.md`: the bar for how a game looks,
  moves and sounds, and how to get there. Read it before you write the game.
- `${CLAUDE_PLUGIN_ROOT}/template/`: a small game that passes every check. Start from it.
- `${CLAUDE_PLUGIN_ROOT}/tools/doctor.mjs`: the game doctor.
- `${CLAUDE_PLUGIN_ROOT}/tools/preview.mjs`: the local preview.

A whole escape game for school (story, puzzles, graded hints, images, independent review): use
the skill `escape-game-gesamt`. It runs the full design process and uses this skill to build.

## Steps

1. **Start.** New game: copy the template into a new folder (`cp -R
   "${CLAUDE_PLUGIN_ROOT}/template" <game-folder>`). Existing game: work in its folder, read its
   `GAME.md` and `AGENTS.md` first.
2. **Plan** in a few lines: scenes, the puzzle in each scene, its answer, how the player gets to
   the end. Plan the look too: one drawing style, the background of each scene and the things
   the player touches, from the platform library when the connection is there (`library.md`,
   `media.md`), plus motion and sounds (`look-and-feel.md`). Write the plan into `GAME.md`.
3. **Write the game.** Keep the house rules of the format: player texts only in
   `texts/<lang>.json`, teacher values in `content.json`, answers only in `puzzles.json`, code in
   `src/` (one file per scene), media in `assets/` loaded with `game.asset(path)` (where to get them: `media.md`). No files from
   other sites. **Make it look like a game:** every scene is a picture of a place with the
   puzzle in it, things move and answer every tap, and there are sounds. Meet the bar in
   `look-and-feel.md`; a working game on a plain background is not done. For statistics beyond puzzles, hints and the finish (counted without code),
   declare events in `manifest.json` `events` and send them with `game.track(name, data)`.
   **Poster:** replace the template's placeholder `assets/poster.svg` with a picture of this
   game (its setting, mood and title) in the manifest `aspect` (1200×900 for 4:3). Teachers
   pick games by it on the game card and the start page. An SVG you draw is fine; a `webp`,
   `png` or `jpg` too. No answer in it. Keep `poster` in `manifest.json` pointing at it.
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
   node "${CLAUDE_PLUGIN_ROOT}/tools/doctor.mjs" <game-folder>
   ```

   The first line names the doctor version (for example `game-doctor 1.0.0`); `--json` gives
   `{ version, ok, findings }`. The doctor knows the package format of that version. Fix every
   `error` (the upload refuses the package) and every `warning` (a platform feature does not
   work). Fix `tip`s when cheap. Run it again until it says `ready to upload`.
6. **Preview** on your computer, without an account and without a connection:

   ```bash
   node "${CLAUDE_PLUGIN_ROOT}/tools/preview.mjs" <game-folder> --port 0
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

Take a screenshot of every scene at the manifest `aspect` and look at each one. Does it meet the
bar in `look-and-feel.md`? Would a pupil want to play it? Fix what does not.

## Good puzzles (from the content team's process, short)

- The player always sees what to do next and where to put the answer. A wrong answer gets a
  reply in the game, never silence.
- Give each puzzle 2 or 3 hints in `puzzles.json`, from a nudge to the method to a step just
  before the answer. No hint says the answer.
- Each puzzle needs one thought the player must have; no guessing, no pixel hunting. Every
  clue needed is in the game.
- Keep the game logic (state, which puzzle opens what) in one file apart from the screen code,
  so a script can check that the game can be won.
- One look for the whole game: one drawing style, one font family.
- Play it at the manifest `aspect` with touch (iPad) before you upload.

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
- Make it work with touch and mouse: buttons at least 48 px, no hover-only controls.
- Give every element a teacher may want to change (titles, buttons, pictures, inputs) a unique
  `data-id` (or `id`): the platform's AI studio picks elements by it.
