/**
 * Scene "start": one answer puzzle. Texts come from texts/<lang>.json, numbers from content.json.
 * `state` is the game's saved state (src/main.js); `goTo(sceneId)` opens another scene.
 */
export async function startScene(game, root, state) {
  const { maxTries } = game.context.content ?? { maxTries: 5 };
  root.innerHTML = `<h1></h1><form><input autocomplete="off" /><button></button></form><p></p>`;
  const [title, form, result] = [
    root.querySelector('h1'),
    root.querySelector('form'),
    root.querySelector('p'),
  ];
  title.textContent = game.t('start.title');
  form.querySelector('button').textContent = game.t('start.check');
  form.onsubmit = async (event) => {
    event.preventDefault();
    if (state.tries >= maxTries) return game.track('gave-up', { tries: state.tries });
    const attempt = await game.puzzle.attempt('door', form.querySelector('input').value);
    if (attempt.correct) {
      result.textContent = attempt.unlock?.text ?? '';
      if (attempt.solved) await game.finish({ score: 1 });
      return;
    }
    state.tries += 1;
    await game.saveState(state);
    result.textContent = `${game.t('start.wrong')} ${game.t('start.tries', { count: state.tries, max: maxTries })}`;
  };
  // After onsubmit: once the title shows, the form works (tests/playthrough.json waits for it).
  await game.puzzle.start('door');
}
