#!/usr/bin/env bash
# Copy the game doctor, the local preview, the game template and the format docs from a local
# checkout of the editor repo (gradientzero/exitgame-editor) into this plugin.
#
#   scripts/sync-from-editor.sh <path-to-editor-checkout> [--no-build]
#
# Builds @gradientzero/game-doctor in the editor first (needs pnpm there), unless --no-build.
# Then commit the changes and bump "version" in plugins/exitgame/.claude-plugin/plugin.json and plugins/exitgame/plugin.json.
set -euo pipefail

editor="${1:?usage: scripts/sync-from-editor.sh <path-to-editor-checkout> [--no-build]}"
root="$(cd "$(dirname "$0")/.." && pwd)"
plugin="$root/plugins/exitgame"
doctor="$editor/packages/game-doctor"
skills="$editor/apps/editor/public/skills"

[ -d "$doctor" ] || { echo "Not an editor checkout: $doctor is missing" >&2; exit 1; }

if [ "${2:-}" != "--no-build" ]; then
  (cd "$editor" && pnpm exec turbo run build --filter=@gradientzero/game-doctor)
fi

cp "$doctor/dist/doctor.mjs" "$doctor/dist/preview.mjs" "$plugin/skills/make-game/tools/"
rm -rf "$plugin/skills/make-game/template"
cp -R "$doctor/template" "$plugin/skills/make-game/template"
cp "$skills/code-game-format.md" "$plugin/skills/make-game/code-game-format.md"
cp "$skills/code-scene.md" "$plugin/skills/make-game/game-sdk.md"

# Record where the copy came from, so a reviewer can compare.
{
  echo "editor commit: $(git -C "$editor" rev-parse HEAD)"
  echo "doctor: $(node "$plugin/skills/make-game/tools/doctor.mjs" "$plugin/skills/make-game/template" | head -n 1)"
} > "$plugin/skills/make-game/tools/SOURCE.txt"

echo "Synced. $(cat "$plugin/skills/make-game/tools/SOURCE.txt" | tr '\n' ' ')"
