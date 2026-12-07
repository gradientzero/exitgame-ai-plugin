---
name: "escape-game-vorschauvideo"
description: "Schritt im Skill make-game (dort starten). Macht direkt nach dem Storyboard (Escape-Game, iPad) und vor der Probeseite ein vertontes Vorschauvideo mit gezeichneten Szenen, Finger, Bildtexten und Sprecher, damit man den Ablauf sieht, bevor Interaktion, Hilfen, Bilder und Bau Arbeit kosten; dazu eine Liste der Hänger fürs Storyboard. Nur auf Wunsch."
user-invocable: false
---

# Vorschauvideo zum Escape-Game-Storyboard (Arbeitsfassung v0.6)

Stand 19.11.2026. **v0.6, Team-Entscheidung 19.11.2026:** Das Video kommt direkt nach dem Storyboard (Schritte 0–5), vor der Probeseite, und liest das Storyboard statt der Szenenliste; Hilfen nur im Sprechertext; Hänger gehen ins Storyboard. **v0.5, Skillprüfung 18.11.2026:** Bedienung wie in den gemeinsamen Vorgaben (Bedienleiste nach Bedienung 4, Inventar mit höchstens 4 Plätzen, kein Protokoll), helfende Figur nach Bedienung 12 (leuchtet nicht, spricht nie von selbst, Fenster öffnet leer), Kette nach dem Skill make-game. Grundlage ist ein Pilot: das vertonte Vorschauvideo zum Storyboard „Der Gegentrank“ (Prozentrechnung, Klasse 7), das der Auftraggeber kommentiert hat, und die danach geschriebene vollständige Szenenliste. Neu in v0.2 sind die Widerspruchsprüfung des Storyboards, die vollständige Szenenliste mit Festlegungen und der Abgleich zwischen Szenenliste und Storyboard. v0.3 passt Begriffe und Hilfen an den Storyboard-Skill v0.8 und den Skill „escape-game-hilfen“ an. v0.4 macht nur noch das Video: Widerspruchsprüfung, Szenenliste und Abgleich stehen jetzt im Skill „escape-game-szenenliste“.

## Zweck

Der Auftraggeber soll ein Spiel ansehen statt ein Storyboard zu lesen, und zwar früh: bevor Probeseite, Hilfen, Bilder und Bau darauf aufbauen. Das Video zeigt das Spiel so, wie es auf dem iPad aussehen könnte, und eine Stimme erklärt es. Es ist eine Skizze für die Entscheidung über Geschichte und Weg, kein Teil des Spiels; die genauen Handgriffe macht danach die Probeseite (Skill escape-game-interaktion). Ändert sich später etwas, wird das Video nicht neu gemacht.

Der zweite Zweck ist genauso wichtig: Im Video muss jeder Klick konkret werden. Dabei fallen Hänger auf, die beim Lesen niemand bemerkt. Im Pilot waren das ein Gegenstand, den man „nebenbei“ mitnehmen sollte, ein Hindernis, das nicht unüberwindbar aussah, eine unrealistische Geste und ein unklarer letzter Schritt. Diese Befunde gehen direkt zurück ins Storyboard (Skill „escape-game-storyboard“), bevor die Probeseite darauf aufbaut.

Kette: escape-game-storyboard (Schritte 0–5) → **escape-game-vorschauvideo** (nur auf Wunsch) → escape-game-interaktion (Probeseite) → … Genaue Reihenfolge: Skill make-game, Schritt 1a (Team-Entscheidung 19.11.2026).

## Voraussetzung

Das Storyboard nach den Schritten 0–5 des Storyboard-Skills: Spielkarte, ausgearbeitetes Storyboard mit Lösungsweg und Fehlwegen, die Prüfungen dort sind gelaufen. Interaktion, Hilfen und Szenenliste gibt es noch nicht. Das Video liest das Storyboard und ändert es nicht selbst; seine Videofelder stehen in einer eigenen Datei (unten).

## Ablauf

### 1. Storyboard übernehmen

Prüfe, dass das Storyboard die Schritte 0–5 abgeschlossen hat, und nimm seinen Stand (Datei, Commit) in die Videodatei auf. Das Video zeigt immer die korrigierte Fassung. Erst danach wird gezeichnet.

Beim Zeichnen stellst du an jedem Schritt die Hängefragen (Prüfauftrag d im Skill „escape-game-storyboard“) noch einmal. Neue Hänger kommen ins Feld `haenger` und gehen an den Hauptagenten zurück: Er legt sie im Storyboard fest (Storyboard-Skill), bevor die Probeseite beginnt. Danach prüfst du, ob die betroffenen Szenen noch zum Storyboard passen, und zeichnest sie nach.

### 2. Umfang festlegen

Räume, Gegenstände, Zahlen, Texte und Fehlerfolgen kommen wörtlich aus dem Storyboard, nichts sonst. Erfinde nichts und triff keine Spielentscheidungen. Wie genau man etwas tippt oder zieht, legt erst die Probeseite fest: Zeig die naheliegende Geste und halte sie schlicht. Was das Storyboard fürs Bild offenlässt, wählst du frei. Fehlt etwas, das das Video zeigen muss, geht die Frage an den Hauptagenten (Festlegung im Storyboard).

Das Video zeigt:
- den ganzen Hauptweg vom Einstieg bis zum Finale,
- am zentralen Rätsel den häufigsten Fehler mit seiner Folge,
- die Hilfe nur im Sprechertext: Die gestuften Hilfen entstehen erst danach (Skill escape-game-hilfen). Ein Satz sagt, welche Hilfeform aus Schritt 0 vorgesehen ist (etwa „Hier könnt ihr später das Porträt fragen“).

Weitere Fehler werden nur im Sprechertext erwähnt.

### 3. Videofelder schreiben

Schreib die Videofelder in `storyboard/vorschau_<spiel>.json` (Format unten), bevor du zeichnest. Sie ändern nichts am Storyboard. Ein kleines Skript prüft, dass jede Angabe in `raetsel` und `ansicht` auf ein Rätsel bzw. einen Raum des Storyboards verweist (Nummer bzw. Name wie in der Spielkarte).

### 4. Stiltest

Zeichne einen einzigen Frame vom zentralen Rätsel in vollem Layout und zeig ihn dem Auftraggeber. Bei Mitsprache „Durchlauf“ (Storyboard-Skill, Schritt 0) entscheidest du selbst und begründest es im Bericht. Erst danach folgen die übrigen Räume.

### 5. Zeichnen

- **Technik:** flache Vektorzeichnungen als SVG in einer HTML-Bühne, gerendert mit Playwright. Das kostet nichts. Gezeichnet ist hier richtig: Die Regel „Nichts vom Programm gezeichnet außer Animationen“ gilt für das Spiel, nicht für dieses Video. Kostenpflichtige Bildgeneratoren nur nach ausdrücklicher Freigabe mit genannten Kosten.
- **Layout, 1920 × 1080:**
  - Links das iPad im Querformat 4:3 mit Rahmen. Darin die Szene mit der Bedienleiste wie in den gemeinsamen Vorgaben (Bedienung 4): oben links Menü und Ton, oben rechts das Inventar mit höchstens 4 Plätzen (darin auch mitnehmbare Texte wie ein Rezept) und der Hilfe-Knopf bzw. die helfende Figur, Zurück unten links. Ein Notizbuch nur, wenn das Storyboard eins vorsieht; eine Frist-Uhr nur, wenn das Storyboard eine vorsieht, und dort, wo es sie zeigt.
  - Keine Leiste für Auftrag oder Protokoll, keine Liste der Versuche, keine Texteinblendungen im iPad-Bild (gemeinsame Vorgaben, Bedienung 8 und Inhalt 10). Erklärungen stehen im Panel rechts und im Sprechertext.
  - Rechts ein Panel: Raum (Nummer von gesamt), Rätselart und Mathematik, ein großer Bildtext, die Rechnung des Teams (Fehler rot), unten der Fortschritt durch die Räume und die Spielminute.
- **Finger:** ein heller Kreis, beim Drücken kleiner und gelblich. Gezogene Gegenstände folgen dem Finger.
- **Lesbarkeit:** Texte auf Gegenständen, die man im Spiel lesen muss, sind groß genug. Kleine Skalen wie einen Messbecher zeigt eine Lupe am Rand.
- **Raumwechsel:** kurz abblenden. Nahansichten (Steinkreis, Waage, Blick in einen Spalt) sind eigene Szenen.
- **Helfer (falls das Spiel einen hat):** Die Figur bzw. der Hilfe-Knopf steht an seinem Platz; kein Gespräch, weil es die Hilfetexte noch nicht gibt. Die Figur leuchtet nie und spricht nie von selbst (gemeinsame Vorgaben, Bedienung 12).
- **Keine Figuren oder Marken** aus fremden Werken, nur eigene, einfache Figuren.
- **Testbilder:** Vor dem ersten vollständigen Rendern zeichnest du Testbilder an den vollsten Momenten jeder Szene und siehst sie dir an.

### 6. Ablauf animieren

Jede Szene ist eine Funktion „Zeit → Zustand“. Bewegungen entstehen aus Stützpunkten mit weicher Überblendung, etwa beim Finger, beim Füllstand, beim Becher oder beim Steinkreis. Bildtexte und Rechnungszeilen erscheinen zu festen Zeitpunkten. Die Gesten folgen dem Lösungsweg des Storyboards.

### 7. Sprechertext

- **Erklären, nicht vorlesen:** was hier passiert, welche Mathematik dahintersteckt, was der typische Fehler ist und was er kostet, und warum etwas so gebaut ist (etwa „Erst sehen die Spielenden, was fehlt, dann suchen sie danach“).
- **Zielgruppe ist das Team, das das Spiel entwickelt.** Fachbegriffe wie „Rätsel mit Grund“ oder „Stufe nach Zech“ gehören nicht in den Sprechertext. Sag stattdessen, was die Mathematik in der Geschichte löst.
- **Zahlen und Einheiten ausschreiben,** etwa „hundertzwanzig Milliliter“ und „dreißig Prozent“. So liest die Stimme sie sicher.
- **Länge:** Pro Szene zwei bis fünf Abschnitte, jeder mit einem Startzeitpunkt in der Szene. Das ganze Video dauert erfahrungsgemäß fünf bis sechseinhalb Minuten.

### 8. Stimme

- **Standard ist kostenlos und lokal:** Piper (`pip install piper-tts`) mit der deutschen Stimme „de_DE-thorsten-high“ von huggingface.co/rhasspy/piper-voices und `length_scale` 1,05.
- Ist das nicht verfügbar, gibt es das Video nur mit Bildtexten, und du sagst das dazu.
- Eine kostenpflichtige Stimme kommt nur nach Freigabe.

### 9. Zeit an den Sprecher anpassen

Das Bild läuft, während der Sprecher spricht. Braucht ein Abschnitt länger als seine Szene, hält das Bild am Ende des Abschnitts an, bis der Sprecher fertig ist. Danach folgen 0,45 s Pause, nach dem letzten Abschnitt 0,8 s. Halte nie während einer Abblende an. Liegt ein Abschnittsbeginn in einer Abblende, verschiebst du ihn dahinter. Kleine Bewegungen wie Flammen, Funkeln und Leuchten laufen in Echtzeit weiter.

### 10. Rendern

- Folge dem Skill „video-making“: 30 fps, eine Datei pro Szene, Screenshots als JPEG mit Qualität 92, direkt in ffmpeg geleitet.
- Rendere erst in einen Dateinamen auf „.part.mp4“ und benenne ihn danach um.
- Danach folgen Verketten mit `-c copy` und die Tonspur mit `-c:v copy`.
- Vier parallele Browserseiten schaffen etwa sechs Minuten Video in rund zehn Minuten.

### 11. Prüfen und abgeben

- Zieh Stichproben-Frames aus dem fertigen Video und miss Länge und Lautstärke.
- Gib ab: das Video, eine Kopie auf den Rechner des Auftraggebers, falls verbunden, die Datei `storyboard/vorschau_<spiel>.json` und die Hängebefunde mit dem, was der Hauptagent daraufhin im Storyboard festgelegt hat. Danach geht es mit der Probeseite weiter (Skill escape-game-interaktion).
- Sag ehrlich, was nicht geprüft wurde, etwa ob die Stimme einzelne Wörter seltsam ausspricht.

## Format der Videofelder

Die Videofelder stehen in einer eigenen Datei `storyboard/vorschau_<spiel>.json` unter dem Schlüssel `szenen`. Sie verweist auf das Storyboard; das Storyboard selbst wird dadurch nicht ergänzt. Eine Szene ist ein Bild im Video, etwa ein Raum oder eine Nahansicht; sie verweist auf ein Rätsel des Storyboards und wiederholt dessen Lösungsweg und Texte nicht.

- `storyboard` (einmal oben in der Datei): Datei und Stand des Storyboards, auf das verwiesen wird.
- `id`: Name der Szene.
- `raetsel`: Nummer des Rätsels wie in der Spielkarte (oder `finale`).
- `ansicht`: Raum wie in der Spielkarte oder Nahansicht („nah“).
- `zeigt`: was im Bild zu sehen ist.
- `bildtext`: die großen Texte im rechten Panel.
- `sprecher`: Abschnitte als [Startzeit in s, Text].
- `haenger`: Hänger, die beim Zeichnen auffallen; jeder geht an den Hauptagenten und wird im Storyboard festgelegt.

Das kurze Beispiel zeigt die Form:

```json
{
  "storyboard": "storyboard/storyboard_gegentrank.md (Stand …)",
  "szenen": [
    {
      "id": "kellertuer",
      "raetsel": "6",
      "ansicht": "nah",
      "zeigt": ["dunkle Treppe", "Laterne kalt", "Zunderdose: Feuerstein, Gras, Fach leer, Pilz auf dem Deckel"],
      "bildtext": ["Dahinter ist es dunkel.", "Das Fach für den Zunder ist leer."],
      "sprecher": [[1.8, "Dahinter ist es dunkel. …"]],
      "haenger": []
    }
  ]
}
```

## Was der Pilot gezeigt hat

- Das Video fand Hänger, die mehrere Prüferrunden am Text übersehen hatten. Die anschließende Hängeprüfung mit einem frischen Prüfer fand zwölf weitere.
- **Bildtexte allein reichten dem Auftraggeber nicht.** Er wollte eine Stimme, die erklärt. Mit Sprecher wurde das Video fünf bis sechs Minuten lang.
- **Die kostenlose Piper-Stimme genügte für den ersten Eindruck.** Der Auftraggeber fand das vertonte Video gelungen; ein kostenpflichtiger Dienst war nicht nötig.
- Ein selbst gezeichneter, flacher Stil mit warmem Licht gefiel. Der Stiltest an einem Frame vor dem Rest hat sich bewährt.
- Testbilder vor dem Rendern fingen Zeichenfehler früh ab, etwa Wasser, das nach oben floss, und ein überlaufendes Protokollfeld.
- Was die Szenenliste im Pilot gezeigt hat, steht im Skill „escape-game-szenenliste“.

## Offene Lücken

- Erst ein Pilot, nur ein Thema.
- Im Pilot entstand das Video wie jetzt vorgesehen aus dem Storyboard, vor der Szenenliste; Ablauf und Zeichnungen standen direkt im Animationscode. Der Pilotcode (Bühne, Räume, Ablauf, Sprecher, Zeitanpassung, Rendern) liegt im Arbeitsstand-ZIP im Ordner „animatic“ und kann als Vorlage dienen.
- Im Pilot gab es noch keine Probeseite; wie gut ein Video vor der Probeseite die Gesten trifft, ist offen.
- Der Pilot zeigte noch eine Leiste mit Protokoll und einen leuchtenden Helfer; beides gilt seit den Team-Entscheidungen vom 17. und 18.11.2026 nicht mehr (siehe Abschnitt 5). Der Pilotcode ist darin keine Vorlage.
- Aussprache der Stimme (etwa „iPad“, „KI“) ist nicht systematisch geprüft.