# Release

Users get a new plugin version only when `version` in
`plugins/exitgame/.claude-plugin/plugin.json` changes. Pushing commits without a version bump
changes nothing for them.

1. Sync from the editor when the doctor, preview, template or format docs changed:
   `scripts/sync-from-editor.sh <path-to-editor-checkout>`. `tools/SOURCE.txt` names the editor
   commit and the doctor version.
2. Bump `version` in `plugin.json` (semver: patch for fixes and text, minor for new skills or a
   new doctor, major for a new package format). Do not set `version` in `marketplace.json`.
3. Open a PR. CI validates the plugin, runs the doctor on the template, smoke-tests the preview
   and builds the skill pack.
4. After the merge, tag main: `claude plugin tag plugins/exitgame --push`. It checks that
   `plugin.json` and the marketplace entry agree and pushes the tag `exitgame--v<version>`. CI
   runs on the tag; the skill pack of that run is the release artifact (EGM-389).
5. Users get it with `/plugin marketplace update exitgame-ai` (or automatically when they turned
   on auto-update under `/plugin` → Marketplaces). Anyone who must stay on one release (the
   online studio, EGM-371) adds the marketplace with a tag:
   `/plugin marketplace add gradientzero/exitgame-ai-plugin#exitgame--v<version>`.

Private repo: users need read access on GitHub and a stored git credential
(`gh auth login`, then `gh auth setup-git`). Claude Code never asks for a password.
