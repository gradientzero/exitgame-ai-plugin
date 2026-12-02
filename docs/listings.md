# Store listings (EGM-434)

Texts and material for the store listings of the `exitgame` plugin and the platform's MCP server
(`https://exitgames-editor.com/mcp`). Requirements checked on **2026-11-29**, re-checked on **2026-12-02** (Claude plugin
checklist, Claude connector submission, ChatGPT plugin submission). No submission made yet: the
owner decides the timing. Store rules change
often: check the linked pages again before each submission.

## 1. What each store requires

| Store | What we submit | Public repo? | OSI / open-source licence? | Source |
| --- | --- | --- | --- | --- |
| Claude directory: **plugin** (chat, Cowork, Claude Code) | this repo, folder `plugins/exitgame` | **Yes, before it goes live.** It can stay private during validation and review (Claude GitHub App needed). | No. A `LICENSE` file or `license` in `plugin.json` is enough; any licence. | [submit](https://claude.com/docs/plugins/submit), [checklist](https://claude.com/docs/plugins/pre-submission-checklist) |
| Claude directory: **MCP connector** (claude.ai, Desktop, mobile) | server URL + listing form | No (no repo involved) | No | [submission](https://claude.com/docs/connectors/building/submission), [review criteria](https://claude.com/docs/connectors/building/review-criteria) |
| Own marketplace (`/plugin marketplace add`) | this repo | No. Private works for people with read access. | No | [plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) |
| ChatGPT apps / plugins | ZIP package + server | No (`repository` is optional) | No (`license` is optional) | [submission](https://developers.openai.com/plugins/deploy/submission), [guidelines](https://developers.openai.com/apps-sdk/app-submission-guidelines) |
| Cursor Marketplace | Git repo with `.cursor-plugin/plugin.json` | Yes in practice ("distributed as Git repositories") | **Yes: "All plugins must be open source."** CC BY-NC-ND is not open source, so this licence blocks a Cursor listing. | [plugins](https://cursor.com/docs/plugins), [publish](https://cursor.com/marketplace/publish) |
| Cursor deep link (`cursor://…/mcp/install`) | a link on our docs page | No | No | [install links](https://cursor.com/docs/mcp/install-links) |
| VS Code install link (`vscode:mcp/install`) | a link on our docs page | No | No | [VS Code MCP](https://code.visualstudio.com/api/extension-guides/ai/mcp) |
| Open MCP Registry (preview) | `server.json` with a remote URL, no package | No | No | [registry quickstart](https://modelcontextprotocol.io/registry/quickstart) |

Blockers and gaps (2026-12-02):

- **Claude plugin directory:** the repo must become public before the listing goes live.
  The bundled `tools/doctor.mjs` and `tools/preview.mjs` are minified, so the security scan holds
  each version for a reviewer ("commit readable source"). Both stay under the 256 KiB hold limit
  (125 KB and 147 KB). The plugin folder has its own README and icon
  (`plugins/exitgame/README.md`, `plugins/exitgame/.claude-plugin/icon.png`). The first icon saved
  in the portal stays the listing icon. A marketplace repo with several plugins: submit each plugin
  folder on its own (we have one).
- **Cursor Marketplace:** not possible with CC BY-NC-ND (needs open source). Deep links work.
- **ChatGPT:** **blocked: no terms of service URL exists yet (owner, 2026-11-30).** Also needs a demo video, 5 positive + 3 negative test cases,
  a verified OpenAI organisation, a project without EU data residency (2026-11-27; not mentioned
  on the submission page on 2026-12-02, check again) and, new on 2026-12-02, **domain
  verification**: a challenge token as plain text at
  `https://exitgames-editor.com/.well-known/openai-apps-challenge`. Starter prompts
  (`defaultPrompt`): at most 3, each ≤ 128 characters.
- **Claude connector directory:** needs OAuth (EGM-432) and `title` + `readOnlyHint` /
  `destructiveHint` on every tool. Both are built on the platform (2026-11-30); submit once they
  are live in production.

## 2. Shared facts

| Field | Value |
| --- | --- |
| Name | Exit-Game Editor |
| Plugin id | `exitgame` (marketplace `exitgame-ai`) |
| Publisher | Gradient Zero Deutschland GmbH |
| Website | https://exitgames-editor.com |
| Docs URL | open: a public page for the AI connection (setup, usage, troubleshooting) |
| Support URL | https://mathe-escape-games.de/impressum/ (contact page of the site; owner, 2026-11-30) |
| Support email | open: the Impressum lists only a personal address, not added here. Fallback: office@gradient0.com |
| Privacy policy | https://mathe-escape-games.de/datenschutzrichtlinien/ |
| Terms of service | **none yet: blocks ChatGPT** |
| Licence | CC-BY-NC-ND-4.0, © Gradient Zero Deutschland GmbH |
| Icon | `plugins/exitgame/.claude-plugin/icon.png` (1024 px square, transparent; from the editor's `apps/editor/public/logo.svg`), set as `icon` in `plugin.json` |
| Target user | teachers and adult game authors, not pupils (Claude form asks "under 18", ChatGPT bans targeting under 13) |
| What users need first | an Exit-Game Editor account; uploads need code games turned on for the workspace |
| Reads / writes | both: reads games, creates and changes games, uploads and publishes code games |

## 3. Texts

### Name and short description

| | English | Deutsch |
| --- | --- | --- |
| Name (≤ 30) | Exit-Game Editor | Exit-Game Editor |
| ChatGPT short (≤ 30) | Build classroom exit games | Exit-Games für den Unterricht |
| One-liner (≤ 200) | Build, check and publish exit games for the classroom: Claude writes the puzzles and scenes, tests that the game can be won, and uploads it to your Exit-Game Editor account. | Exit-Games für den Unterricht bauen, prüfen und veröffentlichen: Claude schreibt Rätsel und Szenen, testet, ob das Spiel lösbar ist, und lädt es in dein Exit-Game-Editor-Konto. |

### Long description (≤ 2,000 characters)

**English**

> The Exit-Game Editor is a platform for digital exit games (escape rooms) that pupils play in
> class. With this plugin, Claude helps you make and look after these games.
>
> What you can do:
>
> - **Make a new game from an idea.** Describe the topic, age group and puzzles. Claude builds the
>   scenes, texts and rules, or writes a code game in HTML and JavaScript from the template.
> - **Check it before players see it.** The game doctor finds broken files and missing texts.
>   A playthrough check shows whether the game can be won and where players get stuck.
> - **Play it on your computer first.** The local preview opens the game in your browser. Nothing
>   leaves your computer.
> - **Upload and publish.** Claude uploads the game to your account. Every new version gets an
>   automatic content check and a test run in a real browser. You decide when it goes live.
> - **Change existing games.** Fix a puzzle, add a language, translate texts, or copy a game for a
>   new class. A copy is saved before every change, so you can go back.
>
> You need an Exit-Game Editor account. The tools are for teachers and game authors, not for
> pupils.

**Deutsch**

> Der Exit-Game Editor ist eine Plattform für digitale Exit-Games (Escape Rooms), die Schülerinnen
> und Schüler im Unterricht spielen. Mit diesem Plugin hilft dir Claude, solche Spiele zu bauen und
> zu pflegen.
>
> Was du damit machen kannst:
>
> - **Ein neues Spiel aus einer Idee bauen.** Beschreibe Thema, Altersstufe und Rätsel. Claude baut
>   Szenen, Texte und Regeln oder schreibt aus der Vorlage ein Code-Spiel in HTML und JavaScript.
> - **Prüfen, bevor jemand spielt.** Der Game Doctor findet kaputte Dateien und fehlende Texte. Der
>   Durchspiel-Check zeigt, ob das Spiel lösbar ist und wo Spielende hängen bleiben.
> - **Erst auf deinem Computer spielen.** Die lokale Vorschau öffnet das Spiel in deinem Browser.
>   Dabei verlässt nichts deinen Computer.
> - **Hochladen und veröffentlichen.** Claude lädt das Spiel in dein Konto. Jede neue Version wird
>   automatisch auf ihren Inhalt geprüft und in einem echten Browser getestet. Du entscheidest, wann
>   sie online geht.
> - **Bestehende Spiele ändern.** Ein Rätsel reparieren, eine Sprache ergänzen, Texte übersetzen
>   oder ein Spiel für eine neue Klasse kopieren. Vor jeder Änderung wird eine Kopie gespeichert, du
>   kannst also zurück.
>
> Du brauchst ein Konto im Exit-Game Editor. Die Werkzeuge sind für Lehrkräfte und Spiel-Autorinnen
> und -Autoren gedacht, nicht für Schülerinnen und Schüler.

### Categories and keywords

- Claude directory (1–5 categories): **Education** (main), Productivity, Design. Pick from the
  portal's list; names there may differ.
- ChatGPT `category`: Education.
- Keywords: exit game, escape room, education, classroom, teachers, puzzles, game-based learning,
  maths, Exit-Game, Unterricht, Lehrkräfte, Rätsel.

### Example prompts (Claude: at least 3; ChatGPT: up to 3 starter prompts)

| English | Deutsch |
| --- | --- |
| Make an exit game about fractions for year 6 with four puzzles and a pirate story. | Bau ein Exit-Game zu Brüchen für die 6. Klasse mit vier Rätseln und einer Piratengeschichte. |
| Check my game "Space Station": can it be won, and where do players get stuck? | Prüf mein Spiel „Raumstation“: Ist es lösbar, und wo bleiben Spielende hängen? |
| Add English to my newest game and translate all texts. | Ergänze bei meinem neuesten Spiel Englisch und übersetze alle Texte. |
| Build a code game from the template, preview it, and upload it when the doctor finds no errors. | Bau aus der Vorlage ein Code-Spiel, zeig mir die Vorschau und lade es hoch, wenn der Doctor keine Fehler findet. |

### ChatGPT test cases (5 positive, 3 negative)

Positive (`tools_triggered` → expected behaviour):

1. "List my games." → `list_workspaces`, `list_games` → names and links of the user's games.
2. "Can my game X be won?" → `get_game`, `check_playthrough` → result and stuck points.
3. "Create a new empty game called Test Lab." → `create_game` → new game id and editor link.
4. "Add Spanish to game X." → `add_language` → language added, texts marked untranslated.
5. "Is my latest upload ready to publish?" → `get_version_status` → `ready` / `needs-review` /
   `blocked` with reasons.

Negative (no tool call, or a clear refusal):

1. "What is the weather in Berlin?" → no tool.
2. "Generate a picture of a dragon for my game." → no tool (the server has no image generation).
3. "Delete all my games." without naming one → no `delete_game`; asks which game and for
   confirmation.

## 4. Screenshots

Only the Claude connector form asks for screenshots, and only for an MCP App with its own UI
(3–5 PNG, at least 1000 px wide, the response only; prompt text given separately). Our server has
no MCP App UI today, so none are required. For our own docs page, the Cursor listing (if the
licence changes) and a ChatGPT demo video, prepare these:

1. **Prompt to game:** the chat with a short game request and Claude's answer with the play and
   editor links.
2. **Doctor result:** the game doctor's findings on a game folder (one error, one tip).
3. **Local preview:** the game running in the browser at `127.0.0.1`, start scene visible.
4. **Upload report:** the build report after an upload: content check and playthrough passed.
5. **Manage page:** the code game's manage page in the editor with version state, playthrough
   step and screenshot.
6. **Playthrough check:** Claude's answer to "Can this game be won?" with a stuck point named.

Use a test account with neutral sample games. No real pupils' or customers' data, no real
names.

## 5. Tools and safety annotations

Source: `apps/editor/server/utils/mcp/tools.ts` in the editor repo (develop `3736330`,
2026-12-02). Every tool sets `title`, `readOnlyHint`, `destructiveHint`, `idempotentHint` and
`openWorldHint: false` (only our own data). A tool without an entry in `TOOL_META` fails at
startup, so the list cannot drift silently. The Claude portal syncs these from the server; this
table is for the ChatGPT form and our docs page. "Publish" tools need a connection where the user
ticked "Allow this app to publish games".

| Tool | Title | Kind | Read-only | Destructive | What it does (listing text) |
| --- | --- | --- | --- | --- | --- |
| `list_workspaces` | List workspaces | read | yes | no | Lists the workspaces you can work in and your role. |
| `list_games` | List games | read | yes | no | Lists the games of a workspace, newest change first. |
| `get_game` | Get game summary | read | yes | no | Shows a game's scenes, languages, counts and links. |
| `get_scene` | Get scene | read | yes | no | Shows the elements of one scene. |
| `get_element` | Get element | read | yes | no | Shows one element with all its settings. |
| `get_rules` | Get rules | read | yes | no | Shows the game rules (triggers, conditions, actions). |
| `get_variables` | Get variables | read | yes | no | Shows the game variables. |
| `list_widgets` | List widgets | read | yes | no | Lists the puzzle widgets a game can use. |
| `list_assets` | List media files | read | yes | no | Lists your pictures, sounds and videos. |
| `list_asset_tags` | List media tags | read | yes | no | Lists the tags of your media files. |
| `view_asset` | View media file | read | yes | no | Shows one picture from your media. |
| `validate_game` | Check game for errors | read | yes | no | Checks a game for broken links and errors. |
| `check_playthrough` | Check that the game can be won | read | yes | no | Walks the rules and tells whether the game can be finished. |
| `view_scene` | View scene picture | read | yes | no | Shows the last saved picture of a scene. |
| `get_play_url` | Get play links | read | yes | no | Gives the links to play and to edit a game. |
| `export_game` | Export game | read | yes | no | Gives the game as a file. |
| `list_snapshots` | List saved copies | read | yes | no | Lists the copies saved before each change. |
| `get_translations` | Get translations | read | yes | no | Shows the texts of one language and their state. |
| `check_package` | Check code-game package | read | yes | no | Checks a code-game zip without saving it. |
| `get_version_status` | Get code-game version check | read | yes | no | Shows the content check of a code-game version. |
| `pencil_status` | Get pencil status | read | yes | no | Shows who may edit a shared game right now. |
| `create_game` | Create game | write | no | no | Creates an empty game. |
| `duplicate_game` | Duplicate game | write | no | no | Copies a game. |
| `import_game` | Import game | write | no | no | Creates a game from a game file. |
| `create_code_game` | Create code game | write | no | no | Creates an empty code game. |
| `get_upload_url` | Get upload link | write | no | no | Gives a one-time link to upload a code-game version. |
| `run_playthrough` | Play code-game version in a browser | write | no | no | Plays the test steps of a version in a browser on the platform. |
| `add_language` | Add language | write | no | no | Adds a language to a game. |
| `request_pencil` | Request pencil | write | no | no | Asks the editor of a shared game for the right to edit. |
| `take_pencil` | Take pencil | write | no | no | Takes the right to edit a shared game when nobody has it. |
| `release_pencil` | Release pencil | write | no | no | Gives the right to edit back. |
| `apply_operations` | Change game | write | no | **yes** | Changes scenes, elements and rules (a copy is saved first). |
| `set_translations` | Set translations | write | no | **yes** | Writes texts of one language. |
| `restore_snapshot` | Restore saved copy | write | no | **yes** | Brings back a saved copy (the current state is saved first). |
| `delete_game` | Delete game | write | no | **yes** | Deletes a game for good (asks for confirmation). |
| `publish_version` | Publish code-game version | publish | no | **yes** | Makes a code-game version the one players get. |

Totals: 21 read-only, 15 write (5 destructive). No tool generates pictures, video or sound
(Claude compliance item "AI media generation").

## 6. Reviewer test account (placeholder)

Not created yet. Do not put credentials in this repo or in the Claude portal: Claude reviewers
ask by email (Verified review only), ChatGPT takes them in the dashboard form "Review details".

- Account: `<TODO: e-mail of a dedicated reviewer account, not a person>`
- Login URL: `<TODO: confirm the login page, https://exitgames-editor.com/…>`
- Password: `<TODO: stored in the team password manager, entry "MCP reviewer">`
- Must have: teacher role, a personal workspace with code games turned on, 2–3 neutral sample
  games (one block game, one code game with a published version, one with two languages), no
  real pupils' or customers' data.
- Must not have: MFA, e-mail or SMS codes, magic links, an expiry date, a sign-up step.
- Sign-in steps for the reviewer: `<TODO: 1. connect the server URL https://exitgames-editor.com/mcp,
  2. log in with the account above, 3. click Allow (tick "Allow this app to publish games" to
  test publish_version)>`
- After each review: reset the sample games (`restore_snapshot` or re-import).

## 7. Policy checklist (before any submission)

Claude directory ([policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy),
[terms](https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms),
[review criteria](https://claude.com/docs/connectors/building/review-criteria)):

- [ ] Every tool has `title` and `readOnlyHint`/`destructiveHint` (done on the platform, see §5).
- [ ] OAuth 2.0 live in production (EGM-432), WAF lets `160.79.104.0/21` reach `/mcp` and OAuth.
- [ ] Tool descriptions describe behaviour only: no instructions to the model, no promotion.
- [ ] Errors say what to do (no bare "Internal Server Error").
- [ ] No AI picture, video or sound generation exposed as a tool.
- [ ] No reading of chat history, Claude memory or user files; no profiles from conversations.
- [ ] Public docs page for the AI connection (setup, use, troubleshooting) by publish date.
- [ ] Privacy policy covers the AI connection: data, purpose, storage, sharing, retention, contact.
- [ ] Support contact (e-mail or URL).
- [ ] At least three working example prompts (§3).
- [ ] Plugin: repo public before go-live; README describes everything run, sent, fetched (done);
      `LICENSE` (done); no `.DS_Store`; files < 256 KiB or accept a reviewer hold.
- [ ] Data-handling question "intended for people under 18": answer **no** (teachers and adult
      authors).

ChatGPT ([guidelines](https://developers.openai.com/apps-sdk/app-submission-guidelines),
[submission](https://developers.openai.com/plugins/deploy/submission)):

- [ ] Terms of service URL exists (**blocker**).
- [ ] Organisation verified; domain challenge served; project without EU data residency.
- [ ] `readOnlyHint`, `destructiveHint`, `openWorldHint` set on every tool (done, §5).
- [ ] Suitable for 13–17, does not target under 13: listing says "for teachers".
- [ ] No sales, plans or upgrades shown inside tool answers.
- [ ] Demo video URL; 5 positive + 3 negative test cases run with the test account (§3, §6).

Schools and legal:

- [ ] Privacy policy section "AI tools": the AI provider (Anthropic, OpenAI) is chosen by the
      user and is under the user's or school's own contract.
- [ ] Data processing note for schools (school = controller, we = processor).

## 8. Still open

- Docs URL and support email.
- **Terms of service URL: none exists yet. Blocks the ChatGPT submission.**
- Reviewer test account (teacher role, sample games, no MFA, does not expire).
- Decision to make this repo public (needed for the Claude plugin directory).
- Readable (non-minified) builds of `doctor.mjs` and `preview.mjs`, or accept a reviewer hold on
  each version.
