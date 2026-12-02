# exitgame-ai-plugin

A Claude Code plugin marketplace with one plugin, `exitgame`. The plugin helps you build code
games for the [Exit-Game Editor](https://exitgames-editor.com): games made of your own HTML and
JavaScript, uploaded as a zip. Claude writes the game from the template, checks it with the game
doctor, lets you play it in a local preview, and uploads it to the platform.

German how-to for the content team: [docs/anleitung.md](docs/anleitung.md).

## Install

In Claude Code:

```
/plugin marketplace add gradientzero/exitgame-ai-plugin
/plugin install exitgame@exitgame-ai
```

The repository is private: you need read access on GitHub and a stored git credential
(`gh auth login`, then `gh auth setup-git`). Update with `/plugin marketplace update exitgame-ai`.

## What is inside

| Path | Owner | Content |
| --- | --- | --- |
| `.claude-plugin/marketplace.json` | gradientzero | the marketplace `exitgame-ai` |
| `plugins/exitgame/skills/make-game/` | gradientzero | skill: package format, game SDK, doctor, preview |
| `plugins/exitgame/skills/publish-game/` | gradientzero | skill: upload and publish through the MCP server |
| `plugins/exitgame/template/` | gradientzero | a small game that passes every check (copied from the editor) |
| `plugins/exitgame/tools/` | gradientzero | `doctor.mjs` and `preview.mjs` (built in the editor repo) |
| `plugins/exitgame/.mcp.json` | gradientzero | the platform's MCP server |
| `plugins/exitgame/content-skills/` | content team | content skills |
| `docs/anleitung.md` | content team | German how-to for the content team |
| `skill-pack/` | gradientzero | extra text for the skill pack without MCP (EGM-389) |

## What the plugin runs, sends and fetches

- `tools/doctor.mjs` reads a game folder or zip on your computer and prints findings. No network.
- `tools/preview.mjs` serves a game folder on `127.0.0.1` (only your computer can open it). No
  outside network. With `--state <file>` it writes the saved game state to that file.
- The MCP server `exit-games` is `https://exitgames-editor.com/mcp`. It reads and changes games
  in your Exit-Game Editor account. You connect once with login (OAuth: `/mcp` → `exit-games` →
  log in → **Allow**); Claude Code keeps the token. The default connection can read and change
  games but not publish: you publish on the game's manage page. Skip the login if you do not
  upload: everything else works without an account.
- An upload sends the game zip to the one-time upload link of the platform, with the header
  `X-Game-Doctor: <version>`.

The bundled `doctor.mjs` and `preview.mjs` are minified builds of `packages/game-doctor` in the
editor repo (`tools/SOURCE.txt` names the commit).

## Maintain

- `scripts/sync-from-editor.sh <editor-checkout>`: copy doctor, preview, template and format docs
  from a local editor checkout.
- `scripts/smoke-preview.sh`: start the preview on the template and check it answers.
- `scripts/build-skill-pack.sh`: build the skill pack without MCP (EGM-389):
  `dist/exitgame-skill-pack-<version>.zip` for claude.ai and `dist/exitgame-chat-pack-<version>.zip`
  (`skill-pack/INSTRUCTIONS.md` plus files to attach) for ChatGPT and other AI tools. CI uploads
  both as an artifact and, on a release tag, as release assets. Teacher how-to (German):
  [docs/lehrkraefte.md](docs/lehrkraefte.md); manual checks: [docs/manual-tests.md](docs/manual-tests.md).
- `scripts/check-skills.mjs`: check the name and description of every skill, ours and the
  content team's.
- Release: [docs/release.md](docs/release.md).

CI (`.github/workflows/ci.yml`) runs on every pull request, on `main` and on release tags. It
validates the marketplace and plugin, checks every skill, runs the doctor on the template,
smoke-tests the preview and builds the skill packs. It does not need the editor repo.

## Licence

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), © Gradient Zero Deutschland GmbH.
Full text: [LICENSE](LICENSE). In plain words:

- You can use the plugin and share it for free, if you name the source.
- You must not change it and share the changed version.
- You must not sell it or use it for commercial purposes.

For any other use, contact office@gradient0.com.

Store listing texts and requirements: [docs/listings.md](docs/listings.md).
