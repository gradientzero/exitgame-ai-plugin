import { connect } from '/vendor/game-sdk/game-sdk.js';
import { startScene } from './scenes/start.js';

// Loads every file of the game first, so it keeps working offline.
const game = await connect();
const root = document.getElementById('scene');
/** Scene id → the function that shows it. Add one per scene. */
const scenes = { start: startScene };
/**
 * The whole game state, saved as one value. `scene` is where the game is: a saved game and the
 * AI studio's scene jump resume there.
 */
const state = (await game.loadState()) ?? { scene: 'start', tries: 0 };

/** Saves the scene as the current one, then shows it. Call it for every scene change. */
async function goTo(sceneId) {
  state.scene = sceneId;
  await game.saveState(state);
  await scenes[sceneId](game, root, state, goTo);
}

await goTo(scenes[state.scene] ? state.scene : 'start');
