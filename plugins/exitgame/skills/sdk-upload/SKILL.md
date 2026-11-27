---
name: sdk-upload
description: Upload a checked code game to the Exit-Game Editor through the platform's MCP server (exit-games) and publish it. Use when the user asks to upload, publish or put a code game online.
---

# Upload a code game

Needs the MCP server `exit-games` of this plugin and a connected account. Check the game with
the skill `sdk-code-game` first: the doctor must report no errors.

## Connect

- Sign-in with OAuth is coming. Until then the server takes a key: in the editor, open
  **Settings → Profile → Keys for your AI tools**, create a key with "Read and change games",
  and enter it in the plugin's option `api_key` (`/plugin` → the `exitgame` plugin → configure,
  or `claude plugin configure exitgame`). Claude Code keeps it in the secure credential store
  and sends it as `Authorization: Bearer <key>`.
- Never ask the user to paste the key into the chat, and never write it into a file.

## Steps

1. **Check** once more: `node "${CLAUDE_PLUGIN_ROOT}/tools/doctor.mjs" <game-folder>`. Note the
   version from the first line (`game-doctor <version>`).
2. **Zip** the folder contents, files at the zip root, no dot files:

   ```bash
   (cd <game-folder> && zip -r -X ../game.zip . -x '.*' -x '*/.*')
   ```

3. **Game.** New game: `create_code_game` (answers `gameId`). Existing game: `list_games` or
   `get_game`. Before you change an existing game, write the `metaJson` of `get_game` into
   `meta.json`: the platform's values win.
4. **Upload.** `get_upload_url` gives a one-time link (15 minutes). Send the zip with the
   doctor version as header, so the report says when your doctor is older than the platform's:

   ```bash
   curl --data-binary @game.zip -H "X-Game-Doctor: <version>" "<uploadUrl>"
   ```

   The answer is the build report: `{ ok, versionId, doctor, errors, warnings, tips }`. Fix the
   errors, check again, and get a new link for the next try.
5. **Publish.** `publish_version` with the `versionId` makes the version live. The older
   version stays and is the undo. Give the user `playUrl` and `manageUrl`.

Limits: at most 10 uploads per hour, zip at most 50 MB. Code games work only in workspaces
where code games are turned on.
