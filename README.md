# Exit-Game AI plugin

Build exit games for the [Exit-Game Editor](https://exitgames-editor.com) by talking to an AI.

You describe the game you want. The AI writes it, checks that it works and can be won, and gives
you a zip file. You upload the zip to the editor. With the connection to your editor account,
the AI can also upload it for you.

**Deutsch:** [weiter unten](#deutsch).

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

## What a game is made of

Every game is one zip with the same folders and files. So you (or the AI) always know where to
look. To change a text, you only touch `texts/`. To change a number, only `content.json`.

| File or folder | What is in it |
| --- | --- |
| `texts/de.json`, `texts/en.json`, … | every text a player sees, one file per language |
| `puzzles.json` | the puzzles, their answers and hints. Players never see this file. |
| `content.json` | numbers and settings a teacher may change |
| `meta.json` | title, description, subject, grades, play time (for the game catalog) |
| `manifest.json` | technical settings: languages, scenes, start page |
| `characters.json` | optional: AI characters players can talk to. Players never see this file. |
| `index.html`, `src/` | the game code, one file per scene (room) |
| `assets/` | pictures, sounds, videos, fonts |
| `tests/playthrough.json` | the steps that win the game. The check uses them to test that the game can be won. |
| `GAME.md`, `AGENTS.md`, `CLAUDE.md` | short notes for people and AI: a map of the game and house rules |

A few rules every game follows:

- Answers live only in `puzzles.json`. The editor checks them, so players cannot read them in the
  game code.
- After loading, the game works without internet. It loads nothing from other websites.
- It works with touch and mouse, for example on an iPad.

Full details: [code-game-format.md](plugins/exitgame/skills/game-kit/code-game-format.md). A
small working example: [template/](plugins/exitgame/skills/game-kit/template/).

## Examples

Write things like this to the AI:

> Build me an exit game about fractions for year 6. Three rooms, a pirate story, in German.
> Give me the zip file at the end.

> Here is my game (zip attached). Make the second puzzle easier and add English.

> The upload shows this report: (paste the report). Fix it and give me a new zip.

> Make a copy of my game "Pirate fractions" for a new class and change the story to space.
> (Needs the connection to your editor account.)

Tip: stay in one chat while you work on one game. Then the AI remembers what it built.

### Quick or the full process

Every game starts with the skill `make-game`. It asks which way fits:

- **Quick path:** a good game in one session. You answer a few questions, agree to a short
  plan, and get the finished game.
- **Full process:** the content team's design process (storyboard, interactions on a test
  page, graded hints, scene list, images, build, independent review), with stops where people
  decide. Write for example "Build an escape game about fractions for year 6 with the full
  process".
- **Change a game:** attach the zip, name the game, or paste the upload report.

Both ways follow the same rules for how a game looks and plays; you can change a few of them for
your game (for example a narrator's text). The design skills are in German; the AI talks to you
in your language. Pictures and sounds come from the editor's library; a media generator such as
fal.ai is optional (connect it as your own MCP server). Details: [skills/](plugins/exitgame/skills/README.md).

### Call the skill directly

Usually you do not need to. The AI picks the skill when you talk about exit games. If it does
not, call the skill by name:

| Tool | Make or change a game | Upload |
| --- | --- | --- |
| Claude Code | `/exitgame:make-game` | `/exitgame:publish-game` |
| claude.ai, Claude Desktop | "Use the make-game skill." | (with the connector) "Upload the game." |
| Codex | `$make-game` | "Upload the game." |
| Cursor, VS Code | `/make-game` | "Upload the game." |

Examples in Claude Code:

```
/exitgame:make-game Build an exit game about the water cycle for year 4, two rooms, in German
/exitgame:make-game Check the game and start the preview
/exitgame:publish-game Upload the game
```

The preview gives you a link like `http://127.0.0.1:8790/`. Open it in your browser and play
the game. After an upload, Claude gives you the link to the game's manage page. You click
**Publish** there.

## Set it up

In Claude and Claude Code, install the **plugin**. It has the skills, the game check and the
preview, and it brings the connection, which is optional. Other tools get the skills as a pack of
files. The two parts:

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
connection.

- **Turn on automatic updates** (once): type `/plugin` → **Marketplaces** → `exitgame-ai` →
  turn on auto-update. It is off by default for marketplaces that are not Anthropic's own. To
  update by hand: `/plugin marketplace update exitgame-ai`.
- **Optional, to upload games:** type `/mcp` → `exit-games` → log in → **Allow**.

To use another server (for example the test server), add it as an extra connection:
`claude mcp add --transport http exit-games-develop https://develop.exitgames-editor.com/mcp`.
Then type `/mcp` → `exit-games-develop` → log in. In claude.ai, add it as a custom connector
(**Settings** → **Connectors** → **Add custom connector**) with the same address. Remove it again
with `claude mcp remove exit-games-develop`.


### Claude (claude.ai and Claude Desktop)

1. **Settings** → **Capabilities**: turn on **Code execution and file creation** (in the new
   layout: **Create and edit files**).
2. **Customize** → **Plugins** → **Add** → **Add marketplace**. Enter
   `gradientzero/exitgame-ai-plugin`.
3. Turn on **Sync automatically** for the marketplace. Then you always get the newest version.
4. Open **Discover**, pick **Exit-Game Editor** and click **Add**.
5. Optional, for uploads from the chat: open the plugin's **Connectors** tab and connect
   `exit-games`. Log in and click **Allow**. On Team and Enterprise plans, an owner adds it.

Without plugins (for example, if your organization does not allow them): **Customize** →
**Skills** → **+** → **Create skill** → **Upload a skill**, and pick `exitgame-skill-pack-….zip`.
Do not unzip it first. You then get updates only when you upload a new pack.

### ChatGPT

1. Unzip `exitgame-chat-pack-….zip`.
2. Make a new **Project**, for example "Exit games".
3. Project settings → **Instructions**: paste all the text from `INSTRUCTIONS.md`.
4. Under **Files**, add `code-game-format.md`, `game-sdk.md`, `schnellweg.md` and
   `exitgame-files.zip`.

Other chat tools (Gemini, Copilot chat and others): most have projects or custom assistants with
instructions and files. Do the same there.

### Other AI coding tools

Codex, GitHub Copilot, Cursor, OpenCode, Pi, Antigravity, Cline, Goose, Amp and most others read
the same skill files. Two steps:

1. **Skills** (needs [Node.js](https://nodejs.org)). In your project folder:
   ```
   npx skills add gradientzero/exitgame-ai-plugin --skill '*'
   ```
   Pick your tool. Keep all skills: `make-game` uses the others. Add `-g` for all your projects. Update later with
   `npx skills update`.
2. **Optional, to upload games:** add the connection `https://exitgames-editor.com/mcp`. You log
   in once in the browser.

| Tool | Connection |
| --- | --- |
| Codex | `codex mcp add exit-games --url https://exitgames-editor.com/mcp`, then `codex mcp login exit-games` |
| OpenCode | `opencode mcp add exit-games --url https://exitgames-editor.com/mcp`, then `opencode mcp auth exit-games` |
| Pi | `.pi/mcp.json`: `{ "mcpServers": { "exit-games": { "url": "https://exitgames-editor.com/mcp" } } }`, then `pi mcp login exit-games` |
| Cursor | `.cursor/mcp.json`: `{ "mcpServers": { "exit-games": { "url": "https://exitgames-editor.com/mcp" } } }`. It asks you to log in. |
| Antigravity | `.agents/mcp_config.json`: `{ "mcpServers": { "exit-games": { "serverUrl": "https://exitgames-editor.com/mcp" } } }` |
| VS Code (Copilot) | Command Palette → **MCP: Add Server** → **HTTP** → the address, name `exit-games` |
| Copilot CLI | `.mcp.json`: `{ "mcpServers": { "exit-games": { "type": "http", "url": "https://exitgames-editor.com/mcp" } } }` |
| Others | Add a remote (HTTP) MCP server with the address above. |

Tools that install plugins in the open [Agent Plugins](https://agent-plugins.org) format can
install `plugins/exitgame` instead: it brings the skills and the connection.

The game check needs [Node.js](https://nodejs.org) 22 or newer on your computer. Without it, the
upload runs the same check and shows you what is missing.

## Deutsch

Bau Exit-Games für den [Exit-Game Editor](https://exitgames-editor.com), indem du mit einer KI
schreibst.

Du beschreibst das Spiel, das du willst. Die KI schreibt es, prüft, ob es funktioniert und lösbar
ist, und gibt dir eine ZIP-Datei. Die lädst du im Editor hoch. Mit der Verbindung zu deinem
Editor-Konto kann die KI das Spiel auch selbst hochladen.

Ausführliche Anleitungen: [für das Content-Team](docs/anleitung.md) (Claude Code) und
[für Lehrkräfte](docs/lehrkraefte.md) (Claude und ChatGPT ohne Verbindung).

### So funktioniert es

```mermaid
flowchart LR
    A["Du: beschreibst das Spiel"] --> B["KI schreibt das Spiel"]
    B --> C["KI prüft es<br/>(Spiel-Doktor)"]
    C -->|Fehler| B
    C -->|fertig| D["ZIP-Datei"]
    D --> E["Hochladen im<br/>Exit-Game Editor"]
    E --> F["Durchspielen, dann<br/>Veröffentlichen"]
```

Deine Spielerinnen und Spieler sehen das Spiel erst, wenn du im Editor auf **Veröffentlichen**
klickst.

### Woraus ein Spiel besteht

Jedes Spiel ist eine ZIP-Datei mit denselben Ordnern und Dateien. So weißt du (und die KI) immer,
wo etwas steht. Für einen neuen Text änderst du nur `texts/`, für eine Zahl nur `content.json`.

| Datei oder Ordner | Was darin steht |
| --- | --- |
| `texts/de.json`, `texts/en.json`, … | alle Texte, die Spielende sehen, eine Datei pro Sprache |
| `puzzles.json` | die Rätsel mit Lösungen und Tipps. Spielende sehen diese Datei nie. |
| `content.json` | Zahlen und Einstellungen, die eine Lehrkraft ändern darf |
| `meta.json` | Titel, Beschreibung, Fach, Klassenstufen, Spieldauer (für den Spielekatalog) |
| `manifest.json` | technische Einstellungen: Sprachen, Szenen, Startseite |
| `characters.json` | optional: KI-Figuren, mit denen Spielende reden. Spielende sehen diese Datei nie. |
| `index.html`, `src/` | der Spiel-Code, eine Datei pro Szene (Raum) |
| `assets/` | Bilder, Töne, Videos, Schriften |
| `tests/playthrough.json` | die Schritte, die das Spiel gewinnen. Die Prüfung testet damit, ob das Spiel lösbar ist. |
| `GAME.md`, `AGENTS.md`, `CLAUDE.md` | kurze Notizen für Menschen und KI: Übersicht und Hausregeln |

Regeln, die jedes Spiel einhält:

- Lösungen stehen nur in `puzzles.json`. Der Editor prüft sie, so können Spielende sie nicht im
  Code lesen.
- Nach dem Laden läuft das Spiel ohne Internet. Es lädt nichts von anderen Webseiten.
- Es geht mit Finger und Maus, zum Beispiel auf dem iPad.

### Beispiele

Schreib der KI zum Beispiel:

> Bau mir ein Exit-Game über Brüche für Klasse 6. Drei Räume, eine Piratengeschichte, auf
> Deutsch. Gib mir am Ende die ZIP-Datei.

> Hier ist mein Spiel (ZIP-Datei angehängt). Mach das zweite Rätsel leichter und ergänze
> Englisch.

> Beim Hochladen kommt dieser Bericht: (Bericht einfügen). Behebe das und gib mir eine neue
> ZIP-Datei.

> Kopiere mein Spiel „Piraten-Brüche“ für eine neue Klasse und mach eine Weltraum-Geschichte
> daraus. (Geht nur mit Verbindung zu deinem Editor-Konto.)

Tipp: Bleib in einem Chat, solange du an einem Spiel arbeitest. Dann weiß die KI noch, was sie
gebaut hat.

Meist wählt die KI den Skill von selbst. Wenn nicht, ruf ihn mit Namen auf: in Claude Code
`/exitgame:make-game` (Hochladen: `/exitgame:publish-game`), in Codex `$make-game`, in Cursor
und VS Code `/make-game`, bei claude.ai „Nutze den Skill make-game.“

```
/exitgame:make-game Bau ein Exit-Game über den Wasserkreislauf für Klasse 4, zwei Räume, auf Deutsch
/exitgame:make-game Prüfe das Spiel und starte die Vorschau
/exitgame:publish-game Lade das Spiel hoch
```

### Einrichten

In Claude und Claude Code installierst du das **Plugin**. Es hat die Skills, die Prüfung und die
Vorschau und bringt die Verbindung mit, die optional ist. Andere Tools bekommen die Skills als
Paket. Die zwei Teile:

- **Mit Verbindung zu deinem Editor-Konto** (MCP-Server `https://exitgames-editor.com/mcp`). Die
  KI kann deine Spiele lesen und neue Versionen hochladen. Du meldest dich einmal an.
- **Nur mit Dateien** (Skill-Paket oder Chat-Paket). Die KI macht die ZIP-Datei, du lädst sie
  selbst hoch. Keine Anmeldung nötig. Die Pakete findest du im Editor: **Spiel erstellen** →
  **Code-Spiel** → **Mit meiner KI bauen** → **Zeig mir, wie** → Reiter **Ohne Verbindung**.

Die Menünamen können in deiner Sprache etwas anders heißen.

**Claude Code (empfohlen):** Tippe `/plugin marketplace add gradientzero/exitgame-ai-plugin`,
dann `/plugin install exitgame@exitgame-ai`. Automatische Updates einmal einschalten: `/plugin` →
**Marketplaces** → `exitgame-ai` → Auto-Update an. Optional, zum Hochladen: `/mcp` →
`exit-games` → anmelden → **Erlauben**.

**Claude (claude.ai und Claude Desktop):**

1. **Einstellungen** → **Fähigkeiten**: **Code-Ausführung und Dateierstellung** einschalten.
2. **Anpassen** → **Plugins** → **Hinzufügen** → **Marketplace hinzufügen**. Gib
   `gradientzero/exitgame-ai-plugin` ein.
3. **Automatisch synchronisieren** einschalten. Dann hast du immer die neueste Version.
4. **Entdecken** öffnen, **Exit-Game Editor** wählen, **Hinzufügen**.
5. Optional, zum Hochladen aus dem Chat: im Plugin den Reiter **Konnektoren** öffnen und
   `exit-games` verbinden.

Ohne Plugins: **Anpassen** → **Skills** → **+** → **Skill erstellen** → **Skill hochladen** und
`exitgame-skill-pack-….zip` wählen, ohne sie zu entpacken. Updates gibt es dann nur mit einem
neuen Paket.

**ChatGPT:** Entpacke `exitgame-chat-pack-….zip`. Leg ein neues **Projekt** an. Kopiere den Text
aus `INSTRUCTIONS.md` in die **Anweisungen** des Projekts. Füge unter **Dateien**
`code-game-format.md`, `game-sdk.md`, `schnellweg.md` und `exitgame-files.zip` hinzu. Andere Chat-Tools: genauso
in deren Projekten oder Assistenten.

**Andere KI-Tools (Codex, Copilot, Cursor, OpenCode, Pi, Antigravity und andere):** Skills mit
`npx skills add gradientzero/exitgame-ai-plugin --skill '*'` (alle Skills), die Verbindung wie in der Tabelle im
englischen Teil ([Other AI coding tools](#other-ai-coding-tools)). Die Befehle sind dieselben.

Für die Prüfung brauchst du [Node.js](https://nodejs.org) 22 oder neuer. Ohne Node.js prüft der
Editor beim Hochladen und zeigt dir, was fehlt.

## What runs where

- The game check (`skills/game-kit/tools/doctor.mjs`) and the preview (`skills/game-kit/tools/preview.mjs`) run only on your
  computer. The preview opens on `127.0.0.1`, so only you can see it.
- The connection reads and changes games in your editor account. It cannot publish. You publish
  on the game's manage page.
- An upload sends the game zip to a one-time upload link of the editor.

## For maintainers

- `scripts/sync-from-editor.sh <editor-checkout>`: copy doctor, preview, template and format docs
  from the editor repo. `skills/game-kit/tools/SOURCE.txt` names the commit.
- `scripts/build-skill-pack.sh`: build both packs into `dist/`. CI attaches them to release tags.
- `scripts/smoke-preview.sh` and `scripts/check-skills.mjs`: quick checks. CI runs both on every
  pull request.
- Release: [docs/release.md](docs/release.md). Manual checks: [docs/manual-tests.md](docs/manual-tests.md).

## Licence

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), © Gradient Zero Deutschland GmbH.
Full text: [LICENSE](LICENSE). In plain words:

- You can use the plugin and share it for free, if you name the source.
- You must not change it and share the changed version.
- You must not sell it or use it for commercial purposes.

For any other use, contact office@gradient0.com.
