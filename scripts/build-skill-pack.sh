#!/usr/bin/env bash
# Build the skill pack (EGM-389): the code-game skill without the MCP server, in two variants.
#
# dist/exitgame-skill-pack-<version>.zip  claude.ai: upload under Customize > Skills. One folder
#                                         make-game/ (the folder name must match the skill name).
# dist/exitgame-chat-pack-<version>.zip   ChatGPT and other AI tools: INSTRUCTIONS.md (paste into
#                                         the project or GPT instructions) plus four files to
#                                         attach: three docs and exitgame-files.zip.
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
# One skill named make-game: the technique of game-kit plus the quick path and the shared rules
# of make-game (the full process needs the other skills and is not in the pack).
kit="$plugin/skills/game-kit"
mg="$plugin/skills/make-game"
cp "$kit/"*.md "$pack/"
cp -R "$kit/template" "$kit/tools" "$pack/"
cp "$mg/schnellweg.md" "$mg/anlagen/GEMEINSAME-VORGABEN.md" \
  "$plugin/skills/escape-game-interaktion/anhang-muster.md" "$root/LICENSE" "$pack/"
# A chat has no local preview (nobody can open a link into the sandbox) and no MCP server.
rm -f "$pack/tools/SOURCE.txt" "$pack/tools/preview.mjs"
# All files lie next to SKILL.md in the pack.
sed -i.bak \
  -e 's#`anlagen/GEMEINSAME-VORGABEN.md`#`GEMEINSAME-VORGABEN.md`#g' \
  -e 's#`make-game/anlagen/GEMEINSAME-VORGABEN.md`#`GEMEINSAME-VORGABEN.md`#g' \
  -e 's#the skill `game-kit`#this skill#g' -e 's#skill `game-kit`#this skill#g' \
  "$pack/"*.md
rm "$pack/"*.md.bak
# SKILL.md: the pack is the entry point, so name and description change, and the design rules
# point at the files in the pack.
node -e '
  const fs = require("fs");
  const file = process.argv[1];
  let s = fs.readFileSync(file, "utf8");
  const swap = (from, to) => {
    if (!s.includes(from)) { console.error("SKILL.md: not found: " + from.slice(0, 60)); process.exit(1); }
    s = s.replace(from, to);
  };
  s = s.replace(/^---\n[\s\S]*?\n---\n/, "---\nname: make-game\ndescription: Make or change a code game for the Exit-Game Editor (a game of your own HTML/JS, uploaded as a zip) and check it with the game doctor. Use when the user asks to build, change, fix or check an exit game, escape room or code game for the Exit-Game Editor.\n---\n");
  swap(s.slice(s.indexOf("This skill holds only the technique."), s.indexOf("Files of this skill.")),
    "**What a game is and how it looks and plays** (puzzles, interactions, hints, feedback, pictures,\nmotion, sound): follow `schnellweg.md` (quick path, with the bar a finished game meets) and the\nshared rules `GEMEINSAME-VORGABEN.md` (German); interaction patterns: `anhang-muster.md`. All\nthree lie in this folder.\n\n");
  swap("# Game kit: the technical side of a code game", "# Make a code game");
  swap("the plan comes from `make-game` (scenes, puzzles, interactions, look).", "by `schnellweg.md`, steps 1 and 2.");
  swap("by the rules of `make-game`\n   (`GEMEINSAME-VORGABEN.md`)", "by `schnellweg.md` and\n   `GEMEINSAME-VORGABEN.md`");
  swap("Check it against the\nrules of `make-game` and the choices in `GAME.md`.", "Check it against the\nbar in `schnellweg.md` and the choices in `GAME.md`.");
  fs.writeFileSync(file, s);
' "$pack/SKILL.md"
sed -i.bak -e '/tools\/preview\.mjs`: the local preview/d' "$pack/SKILL.md"
rm "$pack/SKILL.md.bak"
# Steps 6 (preview) and 7 (upload with publish-game) become the chat steps; the sections after them stay.
node -e '
  const fs = require("fs");
  const [file, steps] = process.argv.slice(1);
  const s = fs.readFileSync(file, "utf8");
  const from = s.indexOf("6. **Preview**"), to = s.indexOf("\n## ", from) + 1;
  if (from < 0 || to <= from) { console.error("SKILL.md: steps 6-7 not found"); process.exit(1); }
  fs.writeFileSync(file, s.slice(0, from) + fs.readFileSync(steps, "utf8") + s.slice(to));
' "$pack/SKILL.md" "$root/skill-pack/chat-steps.md"
cat "$root/skill-pack/chat-notes.md" >> "$pack/SKILL.md"
if grep -nE 'CLAUDE_PLUGIN_ROOT|preview|publish-game|MCP' "$pack/SKILL.md"; then
  echo "SKILL.md of the pack still names something the pack lacks (lines above)" >&2
  exit 1
fi
find "$out" -name .DS_Store -delete
(cd "$out" && zip -qr -X "exitgame-skill-pack-$version.zip" make-game)

# --- ChatGPT & co. ---
cp "$root/skill-pack/INSTRUCTIONS.md" "$kit/code-game-format.md" "$kit/game-sdk.md" \
  "$pack/schnellweg.md" "$root/LICENSE" "$chat/"
cp -R "$kit/template" "$chat/files/template"
mkdir -p "$chat/files/tools"
cp "$kit/tools/doctor.mjs" "$chat/files/tools/"
cp "$pack/look-and-feel.md" "$pack/GEMEINSAME-VORGABEN.md" "$pack/anhang-muster.md" "$chat/files/"
find "$chat" -name .DS_Store -delete
(cd "$chat/files" && zip -qr -X ../exitgame-files.zip template tools look-and-feel.md GEMEINSAME-VORGABEN.md anhang-muster.md)
rm -rf "$chat/files"
# ChatGPT custom GPTs take at most 8000 characters of instructions.
chars="$(node -p "require('fs').readFileSync('$chat/INSTRUCTIONS.md', 'utf8').length")"
[ "$chars" -le 8000 ] || { echo "INSTRUCTIONS.md has $chars characters, at most 8000" >&2; exit 1; }
(cd "$out" && zip -qr -X "exitgame-chat-pack-$version.zip" exitgame-chat-pack)

echo "Built dist/exitgame-skill-pack-$version.zip and dist/exitgame-chat-pack-$version.zip"
