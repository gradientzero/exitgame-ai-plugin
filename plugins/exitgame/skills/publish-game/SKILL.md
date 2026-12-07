---
name: publish-game
description: Upload a checked code game to the Exit-Game Editor through the platform's MCP server (exit-games) and publish it. Use when the user asks to upload, publish or put a code game online.
---

# Publish a code game

Needs the MCP server `exit-games` of this plugin and a connected account. Check the game with
the skill `game-kit` first (as part of `make-game`): the doctor must report no errors.

## Connect

- Connect once with login (OAuth): in Claude Code, run `/mcp`, pick `exit-games` and log in.
  The editor opens a page; the user logs in and clicks **Allow**. No key to copy. The connection
  shows in **Settings → Profile → Keys for your AI tools** as "Connected app"; the user can turn
  it off there.
- The connection can read and change games. It can **publish** only if the user ticked
  **"Allow this app to publish games"** on the login page. Without that, either:
  - give the user the `manageUrl` (from `create_code_game` or `get_play_url`): they publish the
    version on that page; or
  - the user logs in again (`/mcp` → `exit-games` → re-authenticate) and ticks the box; or
  - the user adds a key from **Settings → Profile → Keys for your AI tools** in their own
    terminal, as a second server:
    `claude mcp add --transport http exit-games-key https://exitgames-editor.com/mcp --header "Authorization: Bearer <key>"`
- Never ask the user to paste a key into the chat, and never write a key into a file.

## Steps

1. **Check** once more: `node "<game-kit>/tools/doctor.mjs" <game-folder>`
   (`<game-kit>` is the folder of the skill `game-kit`, next to this skill's folder). Note the
   version from the first line (`game-doctor <version>`). On `poster-missing`, make the poster first
   (skill `game-kit`, step 3): without it the game card stays empty. Use the local doctor for real games:
   the MCP tool `check_package` takes only small zips (base64 in the request, about 3.9 MB), so
   it fails for most games with media.
2. **Zip** the folder contents, files at the zip root, no dot files:

   ```bash
   (cd <game-folder> && zip -r -X ../game.zip . -x '.*' -x '*/.*')
   ```

3. **Game.** New game: `create_code_game` with `title` (and optional `workspaceId`); it answers
   `gameId`, `manageUrl`, `playUrl`. Existing game: `list_games`, then `get_game` with `gameId`.
   Before you change an existing game, write the `metaJson` of `get_game` into `meta.json`: the
   platform's values win.
4. **Upload.** `get_upload_url` with `gameId` gives a one-time link (15 minutes, up to 50 MB).
   Send the zip with the doctor version as header, so the report says when your doctor is older
   than the platform's:

   ```bash
   curl --data-binary @game.zip -H 'content-type: application/zip' -H "X-Game-Doctor: <version>" "<uploadUrl>"
   ```

   The answer is the build report: `{ ok, versionId, checkState, doctor, errors, warnings, tips }`.
   Fix the errors, check again, and get a new link for the next try.
5. **Look at the checks.** `get_version_status` with `gameId` (and `versionId`) answers the
   content check `state`: `unchecked` (no check yet: normal for a new upload), `checking` (ask
   again in a few seconds), `ready`, `needs-review` (a person looks at it) or `blocked`, with the
   reasons. It also gives `playthrough`: the result of `tests/playthrough.json` in a real browser
   (`passed` / `failed` / `not-run`). `run_playthrough` plays it again (10 per hour) and returns
   the failing step and a screenshot. A failed playthrough is a warning, not a block. At each
   `scene` marker the run keeps the game state, so the AI studio can start the preview in that
   scene; scenes the run does not reach cannot be picked.
6. **Publish.** Every version that is not `blocked` can be published: do not wait for a check.
   `publish_version` with `gameId` and `versionId` makes it live for the user's team and their
   classes; the older version stays and is the undo. If the connection may not publish, give the
   user the `manageUrl` and let them publish there. Give the user `playUrl` and `manageUrl`.

   The content check runs only when the game is public (or a moderator starts it): when the user
   makes the game public, or publishes a version on a public game. Until that version is `ready`,
   people outside the team keep the last checked version. On `needs-review` or `blocked`, change
   the flagged texts or pictures and upload again.

Limits: at most 10 uploads per hour, zip at most 50 MB. Code games work only in workspaces
where code games are turned on.
