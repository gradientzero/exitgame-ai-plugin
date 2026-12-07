# Exit-Game Editor plugin (`exitgame`)

Build exit games for the classroom with Claude. The plugin makes code games (your own HTML and
JavaScript) for the [Exit-Game Editor](https://exitgames-editor.com) from a template, checks them
with the game doctor, opens a local preview on your computer, and uploads them to your account
through the platform's MCP server.

Start every game with the skill `make-game` (`/exitgame:make-game`): a new game, quick or with
the full design process, or a change to a game.

## Install

In Claude Code:

```
/plugin marketplace add gradientzero/exitgame-ai-plugin
/plugin install exitgame@exitgame-ai
```

Uploads need an Exit-Game Editor account: connect once with `/mcp` → `exit-games` → log in.
Everything else works without an account.

What the plugin runs, sends and fetches: see the [repository README](../../README.md).

## Support

https://mathe-escape-games.de/impressum/

## Licence

CC BY-NC-ND 4.0, © 2026 Gradient Zero Deutschland GmbH. See [LICENSE](../../LICENSE).
