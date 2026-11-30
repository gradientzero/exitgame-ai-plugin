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

## Eigene Inhalts-Skills

Eure Skills (zum Beispiel Ideen für Geschichten oder Rätsel) gehören in den Ordner
`plugins/exitgame/content-skills/`. Schreib Claude: „Lege im Plugin-Repo einen Inhalts-Skill
‚Rätselideen‘ an und schick ihn als Pull Request.“ Oder bearbeite die Dateien direkt auf
github.com. Nach dem Zusammenführen und einer neuen Version bekommt ihr ihn mit dem Update.
