# Release

Users get a new plugin version only when `version` in
`plugins/exitgame/.claude-plugin/plugin.json` changes. `plugins/exitgame/plugin.json` (Agent
Plugins format, for other AI tools) must say the same; CI checks it. Pushing commits without a version bump
changes nothing for them.

## Steps

1. Sync from the editor when the doctor, preview, template or format docs changed:
   `scripts/sync-from-editor.sh <path-to-editor-checkout>`. `skills/make-game/tools/SOURCE.txt` names the editor
   commit and the doctor version.
   Refresh the library index when it is old or the library changed (`docs/library-index.md`).
2. Bump `version` in both `plugin.json` files (semver: patch for fixes and text, minor for new skills or a
   new doctor, major for a new package format). Do not set `version` in `marketplace.json`.
3. Open a PR. CI checks the JSON files, validates marketplace and plugin, checks every skill's
   name and description (`scripts/check-skills.mjs`, also the content team's), runs the doctor
   on the template, smoke-tests the preview and builds both skill packs.
4. After the merge, tag main: `claude plugin tag plugins/exitgame --push`. It checks that
   `plugin.json` and the marketplace entry agree and pushes the tag `exitgame--v<version>`.
5. CI runs on the tag. The `release` job checks that the tag matches `plugin.json` and creates a
   GitHub release `exitgame--v<version>` with two assets:
   - `exitgame-skill-pack-<version>.zip`: the skill for claude.ai (Customize → Skills → upload).
   - `exitgame-chat-pack-<version>.zip`: `INSTRUCTIONS.md` plus files to attach, for ChatGPT and
     other AI tools.

   The repo is private, so teachers cannot download from GitHub. The platform's download
   (EGM-389, editor side) serves copies of these two files.
6. Before you tell teachers about a new skill pack, run the manual checks in
   [manual-tests.md](manual-tests.md) that the change touches.

## How a release reaches a local install

Claude Code keeps a git clone of the marketplace and reads `plugin.json` from it.

- A user who added the marketplace without a tag
  (`/plugin marketplace add gradientzero/exitgame-ai-plugin`) follows `main`. After the merge in
  step 4 they get the new version with `/plugin marketplace update exitgame-ai`, or at the start
  of Claude Code if auto-update is on (`/plugin` → Marketplaces → `exitgame-ai` → enable
  auto-update). Then they restart Claude Code.
- Anyone who must stay on one release (the online studio, EGM-371) adds the marketplace at a tag:
  `/plugin marketplace add gradientzero/exitgame-ai-plugin#exitgame--v<version>`. To move to a
  newer release, remove the marketplace and add it again with the new tag.
- Check which version is installed: `/plugin` → Installed → `exitgame`.

Private repo: users need read access on GitHub and a stored git credential
(`gh auth login`, then `gh auth setup-git`). Claude Code never asks for a password.
