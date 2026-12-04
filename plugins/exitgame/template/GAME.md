# Game map

- Scenes: `start` (`src/scenes/start.js`): one answer puzzle `door`.
- Start: `index.html` loads `src/main.js`, which connects to the SDK and opens the scene saved in the state (`state.scene`, default `start`). `goTo(sceneId)` saves the scene, then shows it.
- Special mechanics: at most `content.json` → `maxTries` wrong tries.
- Test: `node doctor.mjs .`, then `node preview.mjs . --playthrough` (steps in `tests/playthrough.json`), then upload and play the preview.
