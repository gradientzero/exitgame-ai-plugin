# Exit-Game AI plugin

Build exit games for the [Exit-Game Editor](https://exitgames-editor.com) by talking to an AI.

You describe the game you want. The AI writes it, checks that it works and can be won, and gives
you a zip file. You upload the zip to the editor. With Claude Code, the AI can also upload it for
you.

German how-to for the content team: [docs/anleitung.md](docs/anleitung.md).
German how-to for teachers: [docs/lehrkraefte.md](docs/lehrkraefte.md).

## How it works

```mermaid
flowchart LR
    A["You: describe the game"] --> B["AI writes the game"]
    B --> C["AI checks it<br/>(game doctor)"]
    C -->|problems| B
    C -->|ready| D["Zip file"]
    D --> E["Upload to the<br/>Exit-Game Editor"]
    E --> F["Play it, then<br/>click Publish"]
```

Your players see the game only after you click **Publish** in the editor.

## Examples

Write things like this to the AI:

> Build me an exit game about fractions for year 6. Three rooms, a pirate story, in German.
> Give me the zip file at the end.

> Here is my game (zip attached). Make the second puzzle easier and add English.

> The upload shows this report: (paste the report). Fix it and give me a new zip.

> Make a copy of my game "Pirate fractions" for a new class and change the story to space.

Tip: stay in one chat while you work on one game. Then the AI remembers what it built.

## Set it up

There are two ways to give the AI what it needs:

- **Connection to your editor account** (MCP server `https://exitgames-editor.com/mcp`). The AI
  can read your games and upload new versions. You log in once.
- **Files only** (skill pack or chat pack). The AI makes the zip and you upload it yourself. No
  login needed. Download the packs in the editor: **Spiel erstellen** → **Code-Spiel** →
  **Mit meiner KI bauen** → **Zeig mir, wie** → tab **Ohne Verbindung**.

### Claude Code (recommended)

```
/plugin marketplace add gradientzero/exitgame-ai-plugin
/plugin install exitgame@exitgame-ai
```

This gives you everything: the game skill, the check, a preview on your computer, and the
connection. To log in: type `/mcp` → `exit-games` → log in → **Allow**.

The repository is private. You need read access on GitHub and a stored git login
(`gh auth login`, then `gh auth setup-git`). To update: `/plugin marketplace update exitgame-ai`.

### Claude (claude.ai and Claude Desktop)

1. **Settings** → **Capabilities**: turn on **Code execution and file creation** (in the new
   layout: **Create and edit files**).
2. **Customize** → **Skills** → **+** → **Create skill** → **Upload a skill**. Pick
   `exitgame-skill-pack-….zip`. Do not unzip it first.
3. Optional, for uploads from the chat: **Customize** → **Connectors** → **+ Add** →
   **Add custom connector**. URL: `https://exitgames-editor.com/mcp`. On Team and Enterprise
   plans, an owner adds it in **Organization settings** → **Connectors**.

### ChatGPT

1. Unzip `exitgame-chat-pack-….zip`.
2. Make a new **Project**, for example "Exit games".
3. Project settings → **Instructions**: paste all the text from `INSTRUCTIONS.md`.
4. Under **Files**, add `code-game-format.md`, `game-sdk.md` and `exitgame-files.zip`.

Other chat tools (Gemini, Copilot chat and others): most have projects or custom assistants with
instructions and files. Do the same there.

### Codex

1. Add the connection:
   ```
   codex mcp add exit-games --url https://exitgames-editor.com/mcp
   codex mcp login exit-games
   ```
2. Unzip `exitgame-skill-pack-….zip` and put the `make-game` folder into `~/.agents/skills/`.

### Cursor

1. Add the connection in `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):
   ```json
   { "mcpServers": { "exit-games": { "url": "https://exitgames-editor.com/mcp" } } }
   ```
   Cursor asks you to log in the first time.
2. Unzip `exitgame-skill-pack-….zip` and put the `make-game` folder into `.cursor/skills/` in
   your project.

### VS Code (GitHub Copilot)

1. Open the Command Palette and run **MCP: Add Server**. Pick **HTTP**, enter
   `https://exitgames-editor.com/mcp` and the name `exit-games`. Log in when VS Code asks.
2. Unzip `exitgame-skill-pack-….zip` and put the `make-game` folder into `.github/skills/` in
   your project.

The game check needs [Node.js](https://nodejs.org) 22 or newer on your computer. Without it, the
upload runs the same check and shows you what is missing.

## What runs where

- The game check (`tools/doctor.mjs`) and the preview (`tools/preview.mjs`) run only on your
  computer. The preview opens on `127.0.0.1`, so only you can see it.
- The connection reads and changes games in your editor account. It cannot publish. You publish
  on the game's manage page.
- An upload sends the game zip to a one-time upload link of the editor.

## For maintainers

- `scripts/sync-from-editor.sh <editor-checkout>`: copy doctor, preview, template and format docs
  from the editor repo. `tools/SOURCE.txt` names the commit.
- `scripts/build-skill-pack.sh`: build both packs into `dist/`. CI attaches them to release tags.
- `scripts/smoke-preview.sh` and `scripts/check-skills.mjs`: quick checks. CI runs both on every
  pull request.
- Release: [docs/release.md](docs/release.md). Manual checks: [docs/manual-tests.md](docs/manual-tests.md).
  Store listings: [docs/listings.md](docs/listings.md).

## Licence

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), © Gradient Zero Deutschland GmbH.
Full text: [LICENSE](LICENSE). In plain words:

- You can use the plugin and share it for free, if you name the source.
- You must not change it and share the changed version.
- You must not sell it or use it for commercial purposes.

For any other use, contact office@gradient0.com.
