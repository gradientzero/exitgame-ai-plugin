# House rules for this game

Read `GAME.md` first: it maps the scenes and where the logic lives.

- Every text a player sees lives in `texts/<lang>.json` (nested keys, `game.t('start.title')`). No player text in code.
- Numbers and settings a teacher may change live in `content.json` (`game.context.content`).
- Puzzles and their answers live only in `puzzles.json`. Never write an answer into another file.
- Talk to the platform only through the game SDK (`/vendor/game-sdk/game-sdk.js`): saving, puzzles, hints, finish.
- Statistics: puzzle tries, hints and the finish are counted without code. For more, declare an event in `manifest.json` `events` (fields: `number`, `boolean` or a list of texts, never free text) and send it with `game.track(name, data)`.
- Offline rule: after the load the game must work without a connection. Load pictures, sounds and films with `game.asset(path)`; never load files from other sites.
- Code goes into `src/` (`src/scenes/<sceneId>.js`), media into `assets/`.
- Poster: a picture of the game in `assets/` (4:3: 1200×900), set as `poster` in `manifest.json`. The platform shows it on the game card and the start page; replace the placeholder with a picture of your game.
- Check before every upload: `node doctor.mjs .` (from `/vendor/game-doctor/doctor.mjs`).
- Play it locally: `node preview.mjs .` (from `/vendor/game-doctor/preview.mjs`), then open http://127.0.0.1:8790/.
- Keep `tests/playthrough.json` up to date with the game: the steps an automatic player does to finish it (fill each puzzle's answer, click, `expectFinished`). Run it with `node preview.mjs . --playthrough` (needs Playwright on this computer; optional).
- Content rules: games are played by pupils from age 10. No nudity or sexual content, no hate, bullying or extremist symbols, no drugs or self-harm, no gore; violence and scares only as mild as in a children's book (a crime to solve is fine, its details are not). The platform checks every upload (texts and pictures); a flagged version waits for a person before pupils can play it.
