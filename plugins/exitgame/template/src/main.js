import { connect } from '/vendor/game-sdk/game-sdk.js';
import { startScene } from './scenes/start.js';

// Loads every file of the game first, so it keeps working offline.
const game = await connect();
startScene(game, document.getElementById('scene'));
