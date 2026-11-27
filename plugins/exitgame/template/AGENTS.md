# House rules for this game

Read `GAME.md` first: it maps the scenes and where the logic lives.

- Every text a player sees lives in `texts/<lang>.json` (nested keys, `game.t('start.title')`). No player text in code.
- Numbers and settings a teacher may change live in `content.json` (`game.context.content`).
- Puzzles and their answers live only in `puzzles.json`. Never write an answer into another file.
- Talk to the platform only through the game SDK (`/vendor/game-sdk/game-sdk.js`): saving, puzzles, hints, finish.
- Offline rule: after the load the game must work without a connection. Load pictures, sounds and films with `game.asset(path)`; never load files from other sites.
- Code goes into `src/` (`src/scenes/<sceneId>.js`), media into `assets/`.
- Check before every upload: `node doctor.mjs .` (from `/vendor/game-doctor/doctor.mjs`).
- Play it locally: `node preview.mjs .` (from `/vendor/game-doctor/preview.mjs`), then open http://127.0.0.1:8790/.
