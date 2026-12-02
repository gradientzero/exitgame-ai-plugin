#!/usr/bin/env bash
# Build the skill pack (EGM-389): the code-game skill without the MCP server, in two variants.
#
# dist/exitgame-skill-pack-<version>.zip  claude.ai: upload under Customize > Skills. One folder
#                                         make-game/ (the folder name must match the skill name).
# dist/exitgame-chat-pack-<version>.zip   ChatGPT and other AI tools: INSTRUCTIONS.md (paste into
#                                         the project or GPT instructions) plus three files to
#                                         attach: the two docs and exitgame-files.zip.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
plugin="$root/plugins/exitgame"
version="$(node -p "require('$plugin/.claude-plugin/plugin.json').version")"
out="$root/dist"
pack="$out/make-game"
chat="$out/exitgame-chat-pack"

rm -rf "$out"
mkdir -p "$pack" "$chat/files"

# --- claude.ai skill zip ---
cp "$plugin/skills/make-game/"*.md "$pack/"
cp -R "$plugin/template" "$plugin/tools" "$pack/"
cp "$root/LICENSE" "$pack/"
rm -f "$pack/tools/SOURCE.txt"
# In the pack every file sits in the skill folder, not in a plugin.
sed -i.bak \
  -e 's#${CLAUDE_PLUGIN_ROOT}/skills/make-game/#${CLAUDE_PLUGIN_ROOT}/#g' \
  -e 's#${CLAUDE_PLUGIN_ROOT}#<skill folder>#g' \
  "$pack/SKILL.md"
rm "$pack/SKILL.md.bak"
grep -q 'CLAUDE_PLUGIN_ROOT' "$pack/SKILL.md" && { echo "SKILL.md still names the plugin root" >&2; exit 1; }
cat "$root/skill-pack/chat-notes.md" >> "$pack/SKILL.md"
find "$out" -name .DS_Store -delete
(cd "$out" && zip -qr -X "exitgame-skill-pack-$version.zip" make-game)

# --- ChatGPT & co. ---
cp "$root/skill-pack/INSTRUCTIONS.md" "$plugin/skills/make-game/code-game-format.md" \
  "$plugin/skills/make-game/game-sdk.md" "$root/LICENSE" "$chat/"
cp -R "$plugin/template" "$chat/files/template"
mkdir -p "$chat/files/tools"
cp "$plugin/tools/doctor.mjs" "$chat/files/tools/"
find "$chat" -name .DS_Store -delete
(cd "$chat/files" && zip -qr -X ../exitgame-files.zip template tools)
rm -rf "$chat/files"
# ChatGPT custom GPTs take at most 8000 characters of instructions.
chars="$(node -p "require('fs').readFileSync('$chat/INSTRUCTIONS.md', 'utf8').length")"
[ "$chars" -le 8000 ] || { echo "INSTRUCTIONS.md has $chars characters, at most 8000" >&2; exit 1; }
(cd "$out" && zip -qr -X "exitgame-chat-pack-$version.zip" exitgame-chat-pack)

echo "Built dist/exitgame-skill-pack-$version.zip and dist/exitgame-chat-pack-$version.zip"
