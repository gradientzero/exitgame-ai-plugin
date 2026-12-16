# Code game: package format

A code game is a whole game made of your own HTML/JS, not of blocks. You upload it as a **zip of one static folder**. The platform checks it, stores it as a new version and shows a report. Machine-readable rules: `/vendor/game-sdk/manifest.schema.json` (JSON schema of every package file, plus `standardLists`). Check a package before you upload it with the game doctor (below).

This page describes **format 2** (`"format": 2`). Format 1 packages still work exactly as before; the doctor gives them a tip to move (see "Format 1" at the end). A starting template is in the plugin's `template/` folder (and `packages/game-doctor/template/` in the platform repo): copy it and change it.

## Folder

Every game has the same shape, so a person or an AI agent finds things fast: a text change touches only `texts/`, a number change only `content.json`.

| Path                | Content                                                                                                                                                                       |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `manifest.json`     | the technical part: format, languages, SDK version, scenes and more (below). Required.                                                                                        |
| `meta.json`         | catalog data: title, description, subject, grades, play time and more (below). Optional; the doctor warns for missing fields. Never served (the platform reads it at upload). |
| `texts/<lang>.json` | every text a player sees, one file per language in `languages`. Keys may nest; the game reads them with `game.t('intro.title')`.                                              |
| `content.json`      | numbers, data and settings a teacher may change. Optional. The game reads it as `game.context.content`.                                                                       |
| `puzzles.json`      | your puzzles with their plain answers. Required (may be `[]`). **Never served to players.**                                                                                   |
| `characters.json`   | AI characters for `game.ai.chat()`: id → instructions (below). Optional. **Never served to players.**                                                                         |
| `index.html`        | start page (or the file in `entry`).                                                                                                                                          |
| `src/`              | your code; one file per scene: `src/scenes/<sceneId>.js`.                                                                                                                     |
| `assets/`           | pictures, sounds, films, fonts.                                                                                                                                               |
| `AGENTS.md`         | a few lines of house rules for AI agents, and "Read GAME.md first". Never served.                                                                                             |
| `CLAUDE.md`         | only the line `@AGENTS.md` (Claude Code imports it). A copy, not a link: the upload refuses links. Never served.                                                              |
| `GAME.md`           | a short map: scenes, where the logic lives, special mechanics, how to test. Never served.                                                                                     |
| `tests/`            | `tests/playthrough.json`: the steps that finish the game automatically (below). May hold answers. Never served.                                                               |

The files sit at the zip root, not in a sub-folder. `.md` files stay in the source and are never served to players. A missing `AGENTS.md`, `CLAUDE.md` or `GAME.md`, or code and media outside `src/` and `assets/`, is a tip, not an error.

## manifest.json

```json
{
  "format": 2,
  "languages": ["de", "en"],
  "sdk": [1],
  "entry": "index.html",
  "version": "1.2",
  "changes": "Harder lock puzzle, new hint in the lab",
  "poster": "assets/poster.webp",
  "aspect": "4:3",
  "scenes": [{ "id": "lab", "name": "Labor" }],
  "parameters": {
    "rounds": { "type": "number", "default": 3, "min": 1, "max": 5, "label": "Rounds" }
  },
  "events": {
    "potion-mixed": { "fields": { "amount": "number", "color": ["red", "blue"], "hot": "boolean" } }
  }
}
```

- `format`: `2`.
- `languages`: two-letter codes (`de`, `en`, …). The first one is the original language.
- `sdk`: the game SDK API versions your game speaks. Today `[1]`.
- `entry`: start page. Default `index.html`.
- `version`: your own label. The game gets it as `game.context.gameVersion`, so it can migrate an old saved state.
- `changes`: what this version changed, in a few words (at most 200 characters). The manage page shows it next to `version` in the version list. Set it before every upload; a format-2 package without it gets a tip (`changes-missing`).
- `poster`: the picture on the game card and the start page (`webp`, `png`, `jpg` or `svg` in `assets/`, in the game's aspect: 1200×900 for 4:3). Not required, but the doctor warns without one (`poster-missing`): a game without it shows an empty card.
- `aspect`: `4:3` (default, iPad) or `16:9`.
- `scenes`: names for puzzle `sceneId`, for the teacher's statistics and for the AI studio's "Start at" list (see "Scenes and the AI studio").
- `parameters`: values a teacher may change later. Same keys as widget settings (`label`, `description`, `min`, `max`, `step`, `integer`, `options`, `control`), plus `type` (`number`, `string`, `boolean`) and `default`. No editor form yet.
- `events`: the game's own events for the teacher's statistics (see "Statistics" below). Name: `a–z`, `0–9`, `-`, at most 40 characters. Field types: `"number"`, `"boolean"` or a list of allowed texts. No free text (pupil privacy). At most 30 events, 8 fields each.
- `features`: platform features that cost the game's AI budget and are off until you list them. Today only `"speech"` (`game.speech.say()` / `listen()`, below). The doctor warns when your code calls speech without it.
- `title` is allowed here too (per language), but its place is `meta.json`.

## meta.json

```json
{
  "title": { "de": "Das Leuchtturm-Rätsel", "en": "The lighthouse puzzle" },
  "description": {
    "de": "Bring das Licht wieder an, bevor das Schiff kommt.",
    "en": "Turn the light back on before the ship arrives."
  },
  "subject": "math",
  "topics": ["fractions"],
  "grades": ["7-8"],
  "playTime": 30,
  "players": "team",
  "gameType": "escape-room",
  "tags": ["chemistry", "lab"],
  "authors": ["Class 7b"],
  "licence": "CC BY 4.0",
  "libraryAssets": [{ "type": "image", "id": "abc123", "path": "assets/lighthouse.webp" }]
}
```

Every field is optional; the doctor warns when `title`, `description` (in the first language), `subject`, `grades` or `playTime` is missing, because the game then misses from the catalog filters.

Standard lists (also in the schema as `standardLists`). A value outside them is fine (a tip only), but the platform takes only standard values into its catalog fields. Free words go into `tags`.

- `subject`: `math`, `other`. `topics` of `math`: `arithmetic`, `fractions`, `percentages`, `geometry`, `measures`, `algebra`, `functions`, `stochastics`, `logic`.
- `grades`: `1-2`, `3-4`, `5-6`, `7-8`, `9-10`, `11-13`.
- `playTime` (minutes): `15`, `20`, `30`, `45`, `60`.
- `players`: `solo`, `team`, `both`.
- `gameType`: `escape-room`, `quiz`, `adventure`, `puzzle`, `simulation`.

`libraryAssets` lists the files you copied from the platform library (see "Pictures and sounds from the platform library" below). It is only a back link; the game always loads its own copy.

**The platform is the source of truth.** At every upload, `meta.json` fills only the game fields that are empty on the platform: description, subject, topics, grades, play time, players, game type, tags and authors (authors are kept for exports, never shown). Until the first publish, the `poster` of the latest upload is the game's card picture. The title is never empty (you give one at create time), so the first publish replaces it with the package title (first language, at most 50 characters); later publishes keep the platform title. When a later upload differs from a value set on the platform, the report says "the platform keeps X". Teachers can change these values on the game's manage page ("Edit info"). The export (download) and the MCP tool `get_game` give you `meta.json` with the current platform values: write it into your folder before you change the game.

## texts/&lt;lang&gt;.json

```json
{ "intro": { "title": "Das Labor", "start": "Los geht's" }, "wrong": "Noch nicht." }
```

Keys: at most 64 letters, digits, `_` and `-` per level (no dots inside a key); nest objects for groups. The game reads `game.t('intro.title')` and `game.t('wrong')`. `{name}` placeholders are filled from `game.t(key, { name })`. Every text a player sees belongs here, so the platform can translate it.

**Add a language on the platform:** on the game's page in the dashboard, "Languages" → pick a language → "Add language". The AI translates `texts/<original>.json` of the newest version (puzzle answers stay as they are; `{name}` placeholders are kept), writes `texts/<lang>.json`, adds the language to `manifest.json` (and the title and description to `meta.json`) and builds a new version; publish it to let players use it. "Translate missing texts" fills only the keys a language lacks, "Translate again" redoes all of them. It costs the teacher's AI budget and counts as an upload (10 per hour). A text the AI could not translate keeps the original wording. Your next upload replaces the version: put the new `texts/<lang>.json` into your folder first (publish the version, then export the game).

## content.json

```json
{ "rounds": 3, "targetSum": 120, "items": ["jar", "flask"] }
```

One JSON object. The game gets it as `game.context.content` (no fetch needed). Later, teachers will change these values on the platform. An answer never goes here: it is served like every other file. At most 256 KB (error `content-too-big`): every play reads it, so keep big data in its own file and load it with `fetch(game.asset(path))`.

## puzzles.json

```json
[
  {
    "id": "safe",
    "name": "Safe",
    "sceneId": "lab",
    "solution": {
      "kind": "answer",
      "inputs": [{ "match": { "type": "number", "answers": [42], "tolerance": 0 } }]
    },
    "hints": [{ "id": "h1", "text": "Count the jars.", "afterSeconds": 60 }],
    "wrongFeedback": "Not yet.",
    "unlock": { "text": "The door opens." }
  },
  { "id": "scale", "name": "Scale", "solution": { "kind": "manual" } }
]
```

- `id`: letters, digits, `_`, `-`. Unique.
- `solution`: `answer` (the platform checks what your code passes to `game.puzzle.attempt`) or `manual` (your code decides and calls `game.puzzle.report`).
  - text match: `{ "type": "text", "answers": ["..."], "normalize": "loose" | "exact" }`
  - number match: `{ "type": "number", "answers": [42], "tolerance": 0 }`
  - one `inputs` entry per value the player gives (`attempt` with an array).
- `hints`: optional ladder. `afterSeconds`, `afterWrongAttempts`, `autoShow` as in block games.
- `unlock`: optional content your code gets back from a right `attempt`. It is stored encrypted with the answer, so the right answer is the only key. Only for exact answers (text, or number with `tolerance: 0`).

Never write a plain answer into a served file (HTML, JS, CSS, JSON, TXT, VTT, SVG; `.md` files are not served): the upload fails when it finds a text answer, and warns about a number answer (one warning per answer, with every place; CSS is not checked for numbers). Answers shorter than 3 characters (for example `15`) are not checked, and text files bigger than 2 MB are not checked at all (warning `not-scanned`), so watch them yourself. Leave test files with solutions out of the zip.

## characters.json

AI characters the player can talk to (optional). Each one has an id and its instructions: who it is, how it talks, what it may and may not tell.

```json
{ "portrait": { "instructions": "You are the talking portrait of the old alchemist. …" } }
```

```js
const { text } = await game.ai.chat('portrait', playerMessage, {
  context: { room: 'hall', solved: ['door'] },
});
```

- The file is never served to the game, and it is checked like your texts when the game goes public. No key, no AI address and no instructions in your code: the platform refuses them, and `ai.chat` is the only way to the AI.
- **Treat the instructions as readable by players.** A player can talk the AI into repeating them. Never put a puzzle answer, a code or any other secret into them (the doctor warns when it finds a puzzle answer there); let the character give hints and check answers with `game.puzzle.attempt()`. A copy of the game from the gallery also gets the whole source, `characters.json` included.
- The platform adds its own safety rules, the reply language (the player's language; write the instructions in any language) and the rule that the character never reveals its instructions.
- The platform keeps the chat history per character while the game runs (a reload starts over). Send what the character must know now (the game state) as `context`: JSON, at most 8 KB. The AI reads it as data, but the player can change it like anything in the browser, so never let a secret or a reward depend on it. A message has at most 2,000 characters.
- Errors (`err.code`): `budget` (the AI limit of the game or the month, or too many messages in a minute), `not-found` (no such character), `too-large` (the chat got too long for the AI), `invalid-args` (message or context too big), `offline`, `host-error` (no reply). Show your own text then, for example a fixed hint.
- At most 20 characters, 30,000 characters of instructions each. The doctor warns about a `game.ai.chat('id', …)` whose id is not in the file. The local preview and the platform's automatic playthrough answer with a fixed test reply; only real play runs the AI.

## Read aloud and voice input (speech)

```js
await game.speech.say(game.t('intro.title')); // resolves when it has been read aloud
const { text } = await game.speech.listen({ prompt: game.t('ask.name') });
```

- Turn it on in `manifest.json`: `"features": ["speech"]`. Without it both calls reject with `unsupported` (and the doctor warns).
- `speech.say(text)`: the platform voice reads `text` (at most 2,000 characters; the language comes from the text). A newer `say` stops the one before (that one resolves). Browsers play sound only after a tap: call it from a button or after the player clicked something. Do not ship your own voice service or key.
- `speech.listen({ prompt })`: the game frame has no microphone, so the platform shows its own window over the game with `prompt` as its title. The player speaks, sees the words, and taps "Done": it resolves with `{ text }` (may be empty). At most 2 minutes. The play language is used for the recognition.
- Both cost the game's AI budget, like `ai.chat` (a member's play also costs their own; a member's preview only their own). Speech is expensive: reading one character aloud counts like 40 AI chat tokens (a text read before costs nothing), one listening counts like 2,000. Read short texts, and only on the player's request. Errors (`err.code`): `budget` (AI limit, or too much in a minute), `unsupported` (speech not turned on, no AI on this platform, no microphone, or the browser blocked the sound), `cancelled` (the player closed the voice window), `offline`, `host-error`. Always offer a typed answer or a button as well: some players have no microphone.
- The local preview prints `say` and answers `listen` with a fixed test text; the platform's automatic playthrough reads nothing aloud and gets the same test text from `listen`.

## Check before you upload (game doctor)

The game doctor checks a package the same way the upload does, without the platform and without an account: `node doctor.mjs <folder-or-zip>` (add `--json` for the machine-readable result). Get the script from `/vendor/game-doctor/doctor.mjs`. It needs Node 22 or newer and nothing else. It prints its version, every finding and a summary; the exit code is 1 when there are errors. With the MCP server, `check_package` runs the same check on a base64 zip (small games), and stores nothing.

Each finding: `{ level, code, file, line, column, message, fix }`.

- `error`: the upload refuses the package (format, safety, plain answers).
- `warning`: the game uploads, but a platform feature does not work (for example no saving without the SDK).
- `tip`: a convention that makes the game easier to change later.

`fix` says what to change. The upload runs the doctor again (the platform's copy is the authority) and names its version in the report; send your local version as the header `X-Game-Doctor: <version>` and the report says when yours is older.

## Preview locally

Play the game on your computer before you upload it, without the platform, an account or a connection: `node preview.mjs <folder>` (get it from `/vendor/game-doctor/preview.mjs`; Node 22 or newer, nothing to install). It runs the doctor first and prints its findings, then serves the game at `http://127.0.0.1:8790/` (only your computer can open it) in a host page that speaks the same SDK as the platform:

- puzzles are checked against `puzzles.json` with the platform's answer check (same normalizing, number reading, hints and `unlock`);
- `texts/<lang>.json` (nested keys flattened, as on the platform), `content.json` as `context.content`, `asset()`, `restart()` and `finish()` work as on the platform;
- the saved state and the puzzle progress stay in memory; `--state state.json` also keeps them in a file;
- puzzle attempts, `game.track()` events (checked against `events`; a dropped one says why), the finish and restarts are printed in the terminal.

Options: `--port <n>` (default 8790), `--lang <code>` (default: the first manifest language), `--state <file>`. Game files are read on every request, so a page reload shows your changes; restart the preview after you change `puzzles.json`, texts or `content.json`. The preview does not apply the game host's security rules (CSP): the doctor and the upload check those.

**Test hook** (Playwright, the play-test skill): the game frame is `[data-testid="code-game-frame"]`; at the finish the page gets the attribute `data-game-finished` (as on the platform), `window.__egeTest.isFinished()` is `true`, and `GET /__preview/status` (or `window.__egeTest.status()`) answers `{ finished, score, state, puzzles: { <id>: { status, attempts, wrongAttempts, hintsUnlocked, hintsShown } }, events }`.

## Automatic playthrough

`tests/playthrough.json` proves that the game can be finished: an automatic player runs its steps in a real browser. Write it together with the game and keep it up to date. It is never served, so it may hold answers; better, let a step type the answer from `puzzles.json`.

```json
{
  "language": "en",
  "steps": [
    { "waitFor": "h1", "text": "My game" },
    { "scene": "lab" },
    { "fill": "input", "answer": "door" },
    { "click": "button" },
    { "expectSolved": "door" },
    { "expectFinished": true }
  ]
}
```

- Selectors are CSS selectors inside the game frame; a step uses the first match.
- `click`: click it. `fill` + `text`: type the text. `fill` + `answer`: type the first right answer of that puzzle (`"input": 1` for the second input of a puzzle with several).
- `waitFor`: wait until it is visible (and contains `text`, when given). Wait for something your code sets after the game is ready, for example a title it writes after it set up the form.
- `expectSolved`: the puzzle is solved. `expectFinished`: the game called `finish()`. Both read the test hook.
- `wait`: wait a fixed number of ms (max 10000); prefer `waitFor`.
- `scene`: `{ "scene": "<sceneId>" }` marks "the game is now in this scene" (an id from manifest `scenes`). Put it right after a `waitFor` on something the scene shows. The platform keeps the game state of that moment (your saved state and the puzzle progress), so the AI studio can start the preview in the scene.
- Every step except `wait` takes `"timeout"` in ms (default 10000, max 60000). The run stops at the first failed step.
- `language`: optional, default the first manifest language. At most 200 steps. Schema: `$defs.playthrough`.

The doctor warns (`playthrough-invalid`) about a wrong shape, an unknown puzzle id or language, and `answer` on a manual puzzle; a format-2 package without the file gets a tip (`playthrough-missing`). A `scene` id that is not in manifest `scenes` is a warning (`playthrough-scene-unknown`); with 2 or more scenes, a scene without a marker is a warning too (`playthrough-scene-missing`).

**Scenes and the AI studio** (two rules for every game with scenes):

1. **Resume into the scene stored in your state.** Keep the current scene in the saved state (for example `state.scene`) and call `saveState()` with it before you show the scene. At the start, read `game.loadState()` and open the scene it names (the first scene when there is none). A "Continue?" and a scene jump in the studio both start the game this way.
2. **The playthrough plays the whole game and marks each scene.** It goes through every scene, with a `scene` step right after each scene shows. The platform records the state at each marker after every upload, so the studio's scenes always fit the version; scenes the run does not reach show as not reachable.

**Run it locally** (optional): `node preview.mjs <folder> --playthrough` runs the doctor, starts the preview, plays the steps headless and prints `PASS`/`FAIL` per step. Exit code 0 = passed, 1 = failed (or the file has errors), 3 = no browser on this computer. It needs Playwright, found from the game folder, the current folder or the global npm modules: `npm install -g playwright && npx playwright install chromium`. With `CHROME_PATH=/path/to/chrome` it uses an installed Chrome instead of Playwright's Chromium. Nothing else of the plugin needs Playwright.

**On the platform**: after each upload the platform plays the file in a real browser (at most 25 s) and shows the result on the manage page: passed, failed (the step, its error and a screenshot) or not run (no browser free; says nothing about the game). MCP: `get_version_status` → `playthrough`, `run_playthrough` plays it again (at most 60 s, 10 per hour) and returns the screenshot. A failure is a warning: the version can still be published.

## Upload

`POST /api/games/<gameId>/code-versions` with the zip as the request body and a `Content-Length` header (curl and browsers send it; without it the answer is 411). The answer is the build report: `{ ok, versionId, doctor, errors: [{ code, file, line, column, message, fix }], warnings: [...], tips: [...], files, bytes }`. A new version is not live until you publish it (`POST /api/games/<gameId>/code-versions/<versionId>/publish`).

With the MCP server: `create_code_game`, then `get_upload_url` (a one-time link: `curl --data-binary @game.zip <uploadUrl>`), then `publish_version`. At most 10 uploads per hour, 1 GB of versions per workspace.

## Limits

- Zip at most 50 MB, at most 500 files, one file at most 25 MB, all files unpacked at most 100 MB.
- Paths: at most 200 characters of `A–Z a–z 0–9 . _ - /`. No `..`, no leading `/`, no links, no file twice.
- Dot files (`.DS_Store`) and `__MACOSX/` are dropped.
- `content.json` at most 256 KB. Per puzzle input at most 50 answers; one `unlock` at most 64 KB as JSON.
- File types: `html js mjs css json txt vtt webp png jpg jpeg gif svg mp3 m4a ogg wav mp4 webm woff woff2`, and `md` (kept in the source, never served). Anything else stops the upload.

## What the game can and cannot do

The game runs in a sandboxed frame on its own site. It cannot read cookies, call the platform, use `localStorage`, register a service worker or load anything from other hosts. Saved state, puzzles, hints and the finish go through the game SDK (`import { connect } from '/vendor/game-sdk/game-sdk.js'`; the game site forwards that path to the platform). `await connect()` first loads every file of the game (the player shows a loading bar) and keeps it in memory. `game.asset('pics/door.webp')` gives a URL of the kept file (path relative to the page), so pictures, sounds and films keep working when the connection drops, also on iPad. Plain relative links work offline only in Chrome: see iPad below. A right `puzzle.attempt()` gives the puzzle's `unlock` as `result.unlock`.

Saved state: `saveState()` keeps one JSON value (max 64 KB) in the player's savegame, together with the puzzle progress. In public play the savegame stays on the device (the player sees "Continue?" on the next visit); in a class session it is stored with the team's session, so the team can continue on another device. A new published version keeps the saved state and the puzzle progress (by puzzle id; removed puzzles are dropped), and the player sees "This game has a new version". So read `game.context.gameVersion` and migrate an older state yourself. `finish()` deletes the savegame and counts a finished play. In a preview of an unpublished version (`mode: 'preview'`) nothing is saved or counted. One page per game: when the frame opens another page, the game stops.

Saving: every `saveState()` is saved at once; in a class session it goes to the server. Call it after a player's action, not on a timer (a clock that saves every second sends a request every second).

Restart: a page reload (`location.reload()`, a link to another page) stops the game. To start over, call `game.restart()`: the platform clears the saved state and the puzzle progress and loads your page again. `restart()` loads the page from the network, so it needs a connection: offline the player refuses it with a short message.

Unsolve: `game.puzzle.unsolve(id)` puts a solved puzzle back to unsolved (for example the player took a piece out again). Its tries still count, and it can be solved again. In a class session the teacher's results keep the solve.

Pause: in a class session the teacher can pause the game. The platform then shows an overlay and blocks input, but it cannot stop your own clocks, timers and animations. Do that yourself: `const stop = game.onPause(() => clock.stop())` and `game.onResume(() => clock.start())`; both return an unsubscribe. If the game is paused at the moment you call `onPause`, the callback runs at once.

iPad (Safari): Safari does not use its cache for files the game loads later, and a `<video>` loads its film in parts from the network. So set `src` of pictures, sounds and films to `game.asset(path)`, not to the plain path, if the game must keep working without a connection. Files your page links in its HTML (scripts, styles) are loaded before `connect()` and need nothing.

## Element ids (AI studio)

In the platform's AI studio a teacher clicks an element in the preview to say what to change. The SDK then reports the clicked element's tag and text and the nearest `data-id` (else `id`) on it or a parent. So give every element a teacher may want to change (titles, buttons, pictures, inputs, characters) a short, unique `data-id` or `id` that is also in your code, for example `<button data-id="door">`. While the teacher picks, the game gets no clicks, taps or keys.

## Statistics (game events)

The platform records how the game is played, without code from you: the start, puzzle attempts (right or wrong; a wrong answer only as a rounded number or a short hash, never the text), hints shown, the scene (from the `sceneId` of the puzzle the game works on), restarts, the finish and idle time (no input for a minute or more). For anything else, declare an event in `manifest.json` `events` and send it:

```js
game.track('potion-mixed', { amount: 3, color: 'red' });
```

- Only declared events with declared fields of the right type are kept; the server drops the rest. The doctor warns (`event-undeclared`) about a `track('name'…)` whose name is not declared, and refuses unknown field types (`events-invalid`).
- Never send names or typed text. Events carry the team's session (class session) or a random id (public play), nothing else about the player.
- Class sessions keep the events of each team for 6 months (the teacher sees a timeline), then only the totals. Public play keeps only totals.
- `track()` is fire-and-forget. The player sends events in batches (every 20 events or 15 s, and when the page closes) and keeps them while offline. A preview of an unpublished version sends nothing.
- Limits: one event at most 512 bytes, 5,000 events per player session; more are dropped.

## Offline rule

After the load, the game must work without a connection. Load pictures, sounds and films with `game.asset(path)`, and never load files from other sites or files that are not in the package. In format 2 the doctor warns (`offline-media`, `offline-missing-file`) about media paths in your code that do not go through `game.asset()`, films and sounds linked in HTML, and local paths (code, HTML `src`/`href`, CSS `url()`) that point to no file in the package. The play test checks the rest by playing with the network off.

## Pictures and sounds from the platform library

The platform has a library of pictures, films and sounds, cleared for use in games on the platform (there is no licence field). Over MCP: find files with `list_assets` (with the code game's `gameId`, it lists only the library), look at a picture with `view_asset`, and get the original with `get_asset_file`. Download it into `assets/` (`curl -o assets/<fileName> <url>`) and load it with `game.asset('assets/<fileName>')`. Never link the library URL in the game: every file must be in the package (offline rule). Then add it to `libraryAssets` in `meta.json`: `{ "type": "image", "id": "<assetId>", "path": "assets/<fileName>" }`. This is only a back link: the manage page shows which files came from the library.

## Format 1

Format 1 (`"format": 1`) still builds as before: `title` in `manifest.json` is required, `texts/<lang>.json` is flat (`{ "key": "text" }`, no nesting), and there is no `meta.json`, `content.json` or layout check. The doctor gives the tip `format-old`. To move: set `"format": 2`, move `title` into `meta.json` and add the other catalog fields, nest the texts if you like, put teacher values into `content.json`, move code into `src/` and media into `assets/`, and add `AGENTS.md`, `CLAUDE.md` and `GAME.md`. Run the doctor until it has no warnings.
