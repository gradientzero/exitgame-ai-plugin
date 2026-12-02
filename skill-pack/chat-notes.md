
## In a chat (claude.ai, no Claude Code)

This section is added by the skill-pack build. It applies when you run in a chat with code
execution, not in Claude Code. `<skill folder>` is the folder of this skill.

- **Start.** If the user attached a game zip (downloaded from the game's manage page), unzip it
  into a new folder and work there. Otherwise copy `<skill folder>/template` into a new folder.
- **Check** with `node <skill folder>/tools/doctor.mjs <game-folder>`. If `node` is missing or
  older than 22, say so in one line, check the rules of `code-game-format.md` by hand, and tell
  the user that the upload runs the same check.
- **Preview:** skip it. The user cannot open a link that points into your sandbox. Tell them to
  play the version on the platform after the upload.
- **Hand over.** Zip the folder contents (files at the zip root, no sub-folder, no `.DS_Store`)
  and give the user the zip as a file to download. Name it after the game, for example
  `bruch-piraten.zip`. Then tell the user in plain words:
  - New game: in the Exit-Game Editor, **Spiel erstellen** → **Code-Spiel** →
    **Mein Spiel hochladen**, pick the zip.
  - Change to an existing game: open the game's manage page (**Verwalten**) →
    **Neue Version hochladen**. The old version stays, so they can go back.
  - Players get the new version only after the user clicks **Veröffentlichen**.
- Talk to the user without tech words: "Prüfung" instead of "doctor", "Datei" instead of
  "package".
