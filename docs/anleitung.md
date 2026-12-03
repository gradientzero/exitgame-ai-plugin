# Anleitung: Spiele mit Claude Code bauen

Für das Content-Team. Du brauchst kein Technik-Wissen. Du schreibst Claude, was du willst, und
Claude erledigt die Schritte.

## Einmal einrichten

1. Du brauchst Claude Code, ein GitHub-Konto mit Zugang zu `gradientzero/exitgame-ai-plugin`
   und Node.js (Version 22 oder neuer). Fehlt Node.js, bitte Claude: „Installiere Node.js 22“.
2. Verbinde GitHub einmal. Bitte Claude: „Richte meinen GitHub-Zugang mit `gh auth login` und
   `gh auth setup-git` ein.“ Ein Browserfenster öffnet sich, dort meldest du dich an.
3. Füge den Plugin-Katalog hinzu. Tippe in Claude Code:

   ```
   /plugin marketplace add gradientzero/exitgame-ai-plugin
   ```

4. Installiere das Plugin:

   ```
   /plugin install exitgame@exitgame-ai
   ```

5. Starte Claude Code neu.

## Aktuell bleiben

Tippe ab und zu:

```
/plugin marketplace update exitgame-ai
```

Oder schalte das automatische Update ein: `/plugin` → „Marketplaces“ → `exitgame-ai` →
Auto-Update an.

## Ein Spiel machen

1. Lege einen leeren Ordner für das Spiel an und öffne Claude Code darin.
2. Schreib, was du willst, zum Beispiel: „Mach mir ein Escape-Spiel über Brüche für Klasse 6,
   drei Räume, auf Deutsch und Englisch.“
3. Claude plant das Spiel, schreibt es und prüft es selbst.

## Prüfen

Schreib: „Prüfe das Spiel mit dem Spiel-Doktor.“ Der Doktor sagt dir, was noch fehlt. Er läuft
auf deinem Computer, ohne Konto. „ready to upload“ heißt: alles gut. Bei Fehlern schreib:
„Behebe die Fehler.“

## Ausprobieren

Schreib: „Starte die Vorschau.“ Claude gibt dir einen Link (zum Beispiel
`http://127.0.0.1:8790/`). Öffne ihn im Browser und spiel das Spiel durch. Das geht ohne Konto
und ohne Internet. Ändere etwas, lade die Seite neu, und du siehst die Änderung.

## Hochladen

Schreib: „Lade das Spiel hoch.“ Beim ersten Mal meldest du dich an: Tippe in Claude Code `/mcp`,
wähle `exit-games` und melde dich im Browser beim Editor an. Klicke dort auf **Erlauben**. Einen
Schlüssel brauchst du nicht.

Claude lädt das Spiel hoch, aber veröffentlicht es nicht. Claude gibt dir den Link zur
Verwaltungsseite des Spiels. Dort klickst du auf „Veröffentlichen“, sobald die Prüfung fertig ist.

## Ein ganzes Escape-Game mit eurem Ablauf

Eure Skills (Storyboard, Interaktion, Hilfen, Szenenliste, Bilder, Bau, Spielprüfung) sind im
Plugin. Schreib zum Beispiel: „Bau ein Escape-Game zu Brüchen für Klasse 6“. Der Skill
`escape-game-gesamt` führt dann durch alle Schritte und hält an, wo ihr entscheidet.

- **Testlink:** Claude lädt jede Runde als neue Version hoch, veröffentlicht sie aber nicht. Ihr
  spielt sie auf der Verwaltungsseite des Spiels an (Vorschau). Dafür braucht ihr ein Konto im
  Arbeitsbereich des Spiels.
- **Veröffentlichen:** erst nach eurer Freigabe 3, genau die geprüfte Version.
- **Bilder und Klänge:** aus der Bibliothek des Editors. Habt ihr einen Bildgenerator verbunden
  (zum Beispiel fal.ai als eigene MCP-Verbindung), nutzt Claude ihn auch. Ohne ihn gibt es kein
  Intro-Video.
- **Technik:** Was sich gegenüber eurem bisherigen Bau ändert (kein `dist/`, keine Prüfsummen,
  Hilfen in `puzzles.json`, KI-Figuren in `characters.json`), steht in
  `content-skills/escape-game-gesamt/anlagen/PLATTFORM.md`. Drei Punkte dort brauchen eure
  Bestätigung (Abschnitt „Bitte bestätigen“).

## Eigene Inhalts-Skills

Ein Skill ist eine Textdatei mit Wissen für Claude, zum Beispiel „So schreiben wir Geschichten“
oder „Gute Rätsel für Klasse 5“. Eure Skills gehören in den Ordner
`plugins/exitgame/content-skills/`, ein Unterordner pro Skill, darin eine Datei `SKILL.md`.
Dieser Ordner gehört euch. Die anderen Ordner (`skills/`, `tools/`, `template/`) pflegen wir.

Jede `SKILL.md` beginnt mit einem kurzen Kopf:

```
---
name: raetselideen
description: Ideen für Rätsel in Mathe-Escape-Games. Nutze das, wenn jemand Rätsel plant.
---
```

Der Name ist gleich wie der Ordnername: nur Kleinbuchstaben, Zahlen und Bindestriche, keine
Umlaute. Darunter schreibt ihr den Text ganz normal.

### Weg 1: mit Claude Code (empfohlen)

1. Bitte Claude einmal: „Hol mir das Repo `gradientzero/exitgame-ai-plugin` in den Ordner
   Plugin-Repo.“ Öffne Claude Code in diesem Ordner.
2. Schreib, was du willst, zum Beispiel: „Lege einen Inhalts-Skill ‚Rätselideen‘ an mit diesen
   Punkten: …“ oder „Ändere im Skill ‚Rätselideen‘ den Abschnitt über Bruchrechnen.“
3. Schreib: „Schick das als Pull Request.“ Claude gibt dir einen Link.

### Weg 2: im Browser auf github.com

1. Öffne <https://github.com/gradientzero/exitgame-ai-plugin> und geh in den Ordner
   `plugins/exitgame/content-skills/`.
2. Neue Datei: **Add file** → **Create new file**. Tippe als Namen `raetselideen/SKILL.md`
   (der Schrägstrich legt den Ordner an). Bestehende Datei: Datei öffnen → Stift-Symbol.
3. Unten auf **Commit changes…** klicken, **Create a new branch** wählen, dann
   **Propose changes** und **Create pull request**.

### Was danach passiert

1. Die automatische Prüfung läuft (ein paar Minuten). Ein grüner Haken heißt: alles gut. Ein
   rotes Kreuz: Klick auf **Details**, dort steht, was fehlt (zum Beispiel „no description“).
   Bitte Claude: „Behebe den Fehler im Pull Request.“
2. Wir schauen kurz drüber und führen den Pull Request zusammen.
3. Wir geben eine neue Version heraus. Ab dann bekommt ihr den Skill mit dem Update (siehe
   „Aktuell bleiben“), danach Claude Code neu starten. Welche Version du hast, siehst du unter
   `/plugin` → „Installed“ → `exitgame`.
