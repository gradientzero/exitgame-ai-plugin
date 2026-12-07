#!/usr/bin/env bash
# Start the local preview on the template and check that it serves the game, the SDK and the
# status endpoint. Usage: scripts/smoke-preview.sh [game-folder]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
game="${1:-$root/plugins/exitgame/skills/make-game/template}"
log="$(mktemp)"

node "$root/plugins/exitgame/skills/make-game/tools/preview.mjs" "$game" --port 0 >"$log" 2>&1 &
pid=$!
trap 'kill $pid 2>/dev/null || true; rm -f "$log"' EXIT

url=""
for _ in $(seq 1 50); do
  url="$(grep -o 'http://127\.0\.0\.1:[0-9]*/' "$log" | head -n 1 || true)"
  [ -n "$url" ] && break
  sleep 0.2
done
[ -n "$url" ] || { cat "$log"; echo "Preview did not start" >&2; exit 1; }

curl -fsS "$url" >/dev/null
curl -fsS "${url}vendor/game-sdk/game-sdk.js" >/dev/null
status="$(curl -fsS "${url}__preview/status")"
echo "$status" | grep -q '"finished":false' || { echo "Unexpected status: $status" >&2; exit 1; }
echo "Preview smoke test passed ($url)"
