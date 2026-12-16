# Code scene: instructions

A code scene is a scene of a block game made of your own HTML/JS. It runs full screen (1280×720 game area, also on iPad with touch) in a sandboxed iframe: no cookies, no network except the game SDK and the game's own images and sounds (`<origin>/assets/…`, absolute URL). A content security policy blocks `fetch`, other hosts and external fonts. Forms work (`<form onsubmit>`), but nothing is sent anywhere. It talks to the game through the game SDK.

The editor puts its own `<!doctype html>`, the policy and a small script in front of your code. That script removes WebRTC (`RTCPeerConnection`, `RTCDataChannel`). The editor also removes `<meta http-equiv="refresh">` and `<link rel="preconnect|dns-prefetch|prefetch|prerender">`. Handle a form in `onsubmit` with `event.preventDefault()`: a real submit is blocked. If the scene opens another page (a link, `location`, a refresh), the game stops the scene and shows a note.

This is a privacy guard: it stops careless code (yours or an AI's) from sending players' data, such as their IP address, to other servers. It is not a jail for hostile code. Hard isolation needs a separate sandbox origin with a CSP header (later, EGM-361).

## Rules

- Write one complete HTML document. Put the code in `<script type="module">`.
- **The only import is the SDK:** `import { connect } from 'https://exitgames-editor.com/vendor/game-sdk/game-sdk.js';` The editor points this at its own server. No other imports, no CDN, no `<script src>`.
- Make it work with touch and mouse: buttons at least 48 px, no hover-only controls.
- Put every text the player reads in the scene's `texts` (key → text) and show it with `game.t(key)`. Then it can be translated. Keys: letters, digits, `_` and `-`.
- Leave the scene with `game.scene.goto(sceneId)`, or let a puzzle's `onSolved` do it.

## API (v1)

```js
const game = await connect(); // throws HostTooOldError (no host) or ApiVersionError

game.context; // { kind, mode: 'play'|'preview'|'competition', language, gameId, capabilities, texts }
// code games also: versionId (the version playing), gameVersion (manifest.version)
game.t('greeting', { name: 'Ada' }); // texts[key] with {name} placeholders; unknown key → the key

await game.loadState(); // what saveState saved last time, or null
await game.saveState({ door: 'open' }); // JSON, max 64 KB (256 KB for all scenes); kept in the savegame

await game.variables.get('score'); // a global variable, by id or name
await game.variables.set('score', 5); // same type as the variable; rules on it fire
const stop = game.variables.subscribe('score', (value) => {}); // now, then on every change

await game.puzzle.attempt('puzzleId', answer); // answer puzzle: the game checks it
// → { correct, solved, feedback?, hintsUnlocked }; the answer itself is never sent to the code
await game.puzzle.report('puzzleId', true); // manual puzzle only: your code checked it
await game.puzzle.hints('puzzleId'); // { unlocked: [{ level, text }], next? }
await game.puzzle.showHint('puzzleId'); // { level, text } of the next unlocked hint, or null
await game.puzzle.start('puzzleId');
await game.puzzle.unsolve('puzzleId'); // a solved puzzle is unsolved again (tries still count); can be solved again

game.track('opened-drawer', { drawer: 2 }); // fire-and-forget; code scenes do not store it yet (code games do, EGM-430)
await game.finish(); // ends the game
await game.scene.goto(sceneId);
```

A failed call rejects with an `SdkError` whose `code` is `unsupported`, `invalid-args`, `too-large`, `not-found`, `host-error` or `timeout` (no answer within 30 s). `ai.chat`, `speech.*` and `inventory.*` exist in the API but a code scene answers `unsupported` for now; check `game.context.capabilities`.

## Puzzles and rules

Declare puzzles in the game (editor, or the `addPuzzle` tool) with the scene as `sceneId`. An answer puzzle with an input without `elementId` takes its answer from `attempt`. Its `onSolved` actions (go to a scene, set a variable, …) run when it is solved, and `puzzle:solved` rules fire. Rules on `variable:change-to` fire when the code sets a variable.

## Example

```html
<!doctype html>
<html>
  <body
    style="margin:0;height:100vh;display:grid;place-content:center;gap:12px;font:24px sans-serif"
  >
    <h1 id="title"></h1>
    <input id="answer" />
    <button id="try" style="min-height:48px"></button>
    <p id="result"></p>
    <script type="module">
      import { connect } from 'https://exitgames-editor.com/vendor/game-sdk/game-sdk.js';
      const game = await connect();
      const $ = (id) => document.getElementById(id);
      $('title').textContent = game.t('title');
      $('try').textContent = game.t('try');
      $('try').onclick = async () => {
        const result = await game.puzzle.attempt('PUZZLE_ID', $('answer').value);
        $('result').textContent = result.correct ? game.t('right') : (result.feedback ?? '');
      };
    </script>
  </body>
</html>
```

with `texts: { "title": "The lab door", "try": "Try", "right": "It opens!" }`.
