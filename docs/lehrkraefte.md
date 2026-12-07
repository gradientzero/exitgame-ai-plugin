# Anleitung für Lehrkräfte: Spiele mit deiner eigenen KI bauen

Du kannst Code-Spiele für den Exit-Game Editor mit deinem eigenen KI-Abo bauen, zum Beispiel
Claude oder ChatGPT. Du brauchst dafür keine Verbindung zwischen KI und Editor. Du tauschst nur
Dateien aus: Die KI gibt dir eine ZIP-Datei, du lädst sie im Editor hoch.

## Was du brauchst

- Ein Konto im Exit-Game Editor, in dem Code-Spiele eingeschaltet sind.
- Ein KI-Abo, zum Beispiel Claude Pro oder ChatGPT Plus.
- Das Paket mit dem Spiel-Wissen für deine KI. Du findest es im Editor bei
  **Spiel erstellen** → **Code-Spiel** → **Mit meiner KI bauen** → **Zeig mir, wie** → Reiter
  **Ohne Verbindung** (oder über den Menüpunkt **Mit deiner KI bauen**):
  - **Paket für Claude** (`exitgame-skill-pack-….zip`)
  - **Paket für ChatGPT und andere** (`exitgame-chat-pack-….zip`)

  Dort führt dich auch **So geht es Schritt für Schritt** durch alles.

## 1. Einmal einrichten

### Claude (claude.ai)

Die Menünamen können in deiner Sprache etwas anders heißen.

1. Öffne claude.ai → **Einstellungen** → **Fähigkeiten** und schalte
   **Code-Ausführung und Dateierstellung** ein.
2. Geh zu **Anpassen** → **Skills** → **+** → **Skill erstellen** → **Skill hochladen**.
3. Wähle `exitgame-skill-pack-….zip`. Entpacke die Datei vorher nicht. (Siehst du nur einen
   Ordner? Siehe „Wenn etwas nicht klappt“ ganz unten.)
4. Der Skill `make-game` steht jetzt in deiner Liste. Lass ihn eingeschaltet.

### ChatGPT (und andere KI-Tools)

1. Entpacke `exitgame-chat-pack-….zip`. Darin sind fünf Dateien.
2. Lege in ChatGPT ein neues **Projekt** an, zum Beispiel „Exit-Games“.
3. Öffne die Projekt-Einstellungen → **Anweisungen**. Kopiere den ganzen Text aus
   `INSTRUCTIONS.md` hinein.
4. Füge unter **Dateien** diese vier Dateien hinzu: `code-game-format.md`, `game-sdk.md`,
   `look-and-feel.md` und `exitgame-files.zip`.

Andere KI-Tools: Fast alle haben „Projekte“ oder eigene Assistenten mit Anweisungen und Dateien.
Mach es dort genauso.

## 2. Ein Spiel bauen oder ändern

**Neues Spiel:** Starte einen neuen Chat (bei ChatGPT im Projekt) und schreib, was du willst:

> Bau mir ein Exit-Game über Brüche für Klasse 6. Drei Räume, eine Piratengeschichte, auf
> Deutsch. Gib mir am Ende die ZIP-Datei.

**Bestehendes Spiel ändern:**

1. Öffne im Editor das Spiel → **Verwalten**. Klick in der Zeile der Version, die du ändern
   willst, auf das Download-Symbol (**Als ZIP herunterladen**). Die Datei heißt wie dein Spiel
   und die Version, zum Beispiel `mein-spiel-1-0.zip`.
2. Hänge die ZIP-Datei im Chat an und schreib, was sich ändern soll:

> Hier ist mein Spiel. Mach das zweite Rätsel leichter und ergänze Englisch. Gib mir am Ende
> die neue ZIP-Datei.

Die KI plant das Spiel, schreibt es und prüft es. Am Ende bekommst du eine ZIP-Datei zum
Herunterladen. Speichere sie auf deinem Computer. Entpacke sie nicht. (Safari entpackt von
selbst: siehe „Wenn etwas nicht klappt“.)

Tipp: Bleib in einem Chat, solange du an einem Spiel arbeitest. Dann weiß die KI noch, was sie
gebaut hat.

## 3. Hochladen

**Als neues Spiel:** Im Editor **Spiel erstellen** → **Code-Spiel** → **Mein Spiel hochladen**
→ **Zip-Datei wählen**.

**Als neue Version eines Spiels:** Öffne das Spiel → **Verwalten** → **Neue Version
hochladen**. Die alte Version bleibt erhalten. Du kannst also jederzeit zurück.

Der Editor prüft die Datei und zeigt dir einen Bericht:

- **Alles in Ordnung:** Spiel die Version mit **Diese Version spielen** durch. Passt alles,
  klick auf **Veröffentlichen**. Erst dann bekommen deine Klassen die neue Version.
- **Etwas fehlt:** Kopiere den Bericht in den Chat und schreib: „Behebe das und gib mir eine
  neue ZIP-Datei.“ Lade die neue Datei wieder hoch.

## Wenn etwas nicht klappt

- **Die KI gibt mir keine Datei, nur Text:** Schreib: „Pack alle Dateien in eine ZIP-Datei zum
  Herunterladen.“ Bei Claude muss die Code-Ausführung eingeschaltet sein (Schritt 1).
- **Der Skill lässt sich nicht hochladen:** Lade die ZIP-Datei so hoch, wie du sie bekommen
  hast, ohne sie zu entpacken oder umzubenennen.
- **Statt einer ZIP-Datei liegt ein Ordner in „Downloads“ (Safari auf dem Mac):** Safari
  entpackt Downloads von selbst. So machst du wieder eine ZIP-Datei:
  - Skill für Claude (Ordner `make-game`): Klick den Ordner mit der rechten Maustaste an →
    **„make-game“ komprimieren**.
  - Spiel: Öffne den Ordner, markiere alle Dateien darin (cmd + A), rechte Maustaste →
    **Komprimieren**. Wichtig: die Dateien, nicht den Ordner selbst.

  Für immer abschalten: Safari →
  **Einstellungen** → **Allgemein** → Haken bei **„Sichere“ Dateien nach dem Laden öffnen**
  entfernen.
- **„Code-Spiele sind für diesen Workspace noch nicht eingeschaltet“:** Melde dich bei uns,
  dann schalten wir sie ein.
- **Du hast eine neue Version der Datei bekommen:** Bei Claude den alten Skill löschen und den
  neuen hochladen. Bei ChatGPT die Anweisungen und die vier Dateien im Projekt ersetzen.
