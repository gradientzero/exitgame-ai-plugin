
## In a chat (claude.ai, no Claude Code)

`<skill folder>` is the folder of this skill.

- **Start.** If the user attached a game zip (downloaded on the game's manage page, **Verwalten** → download icon in the version's row), unzip it
  into a new folder and work there. Otherwise copy `<skill folder>/template` into a new folder.
- **Check** with `node <skill folder>/tools/doctor.mjs <game-folder>`. If `node` is missing or
  older than 22, say so in one line, check the rules of `code-game-format.md` by hand, and tell
  the user that the upload runs the same check.
- Talk to the user without tech words: "Prüfung" instead of "doctor", "Datei" instead of
  "package".
