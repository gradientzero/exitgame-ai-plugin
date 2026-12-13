# Bauvorgaben: Standards beim Bauen

Gehört zum Skill `make-game` und gilt nur fürs Bauen. Das Spiel gehört der Person, die es entwickelt: Was sie im Spielplan festgelegt hat, baust du so. Diese Standards gelten nur für das, was sie offen gelassen hat. Bring keine eigenen Vorlieben ein. Worauf der Tutor beim Begleiten achtet, steht in `make-game/SKILL.md` („Worauf du achtest“); die Technik steht im Skill `game-kit`.

## Standards für die Umsetzung

### Bilder und Figuren
- Bilder aus der Quelle, die die Person gewählt hat (`game-kit/media.md`, `library.md`). Ohne weitere Wünsche: ein Zeichenstil für das ganze Spiel, ein Hintergrundbild je Raum, Dinge zum Anfassen und Figuren freigestellt, damit sie sich bewegen lassen.
- **Immer, auch wenn die Person es anders möchte: keine Texte, Buchstaben und Zahlen in Bildern.** Das Spiel setzt sie selbst auf die Bilder, damit es übersetzt werden kann. Für die Spielenden sieht das gleich aus. Beim Generator bestellst du Bilder ausdrücklich ohne Schrift (`game-kit/media.md`). Haben eigene Bilder der Person Schrift, bitte sie um eine Fassung ohne Schrift oder entferne die Schrift; geht beides nicht, sag ihr, dass dieses Bild nicht übersetzt werden kann.
- Bei einem Generator nur Modelle, deren Bilder man gewerblich nutzen darf.

### Ton und Bewegung
- Ob es Musik, Geräusche, Bewegung und Effekte gibt und wie viel, entscheidet die Person. Ohne Angabe: kurze Klänge für Handlungen und einen Knopf für Ton an und aus.
- Ton startet erst nach dem ersten Tippen, weil Browser es so verlangen. Auf dem iPad ist der Ton oft aus; sag der Person, wenn ein Rätsel nur mit Ton lösbar ist.
- Bewegung und Physik baust du nach `anlagen/bewegung.md` und `game-kit/look-and-feel.md`.

### Bildschirm und Bedienung
1. Format 4:3 (iPad), bedienbar mit dem Finger und am Rechner mit der Maus.
2. Groß genug, damit man es auf dem kleinsten iPad treffen und lesen kann: Tippziele mindestens 1 × 1 cm, Eingabefelder und Tasten 1,5 cm, 2 mm Abstand; Lesetext mindestens 17 Punkte, Zeichen in Rätseln mindestens 24 Punkte. Wie eine Szene das schafft (großes Ding im Bild, Nahansicht), ist frei.
3. Ohne weitere Wünsche: ein Menü mit Ton an/aus und „Neu starten“.
4. **Bedienregeln** für Handlungen mit Dingen, wenn die Person nichts anderes festlegt:
   - Jede Handlung zeigt sofort eine sichtbare Folge; nichts bleibt ohne Antwort.
   - Was sich zurücknehmen lässt, geht auch per Antippen; was etwas verbraucht oder verdirbt, geht nur durch Ziehen, damit es nicht aus Versehen passiert.
   - Was man loslässt, bleibt dort liegen; nur ungültige Orte schicken es sichtbar zurück.
   - Kann ein Fehlversuch etwas verbrauchen, geht der Vorrat nicht aus (sonst Sackgasse).
   - Mengen sind sichtbar (Füllstand, Häufchen, Marke), damit man weiß, wann man aufhören muss.
   - Keine Feinarbeit: kein genaues Ziehen, kein Drehen mit zwei Fingern, keine winzigen Ziele.

## Technik
Alles Technische (Dateiformat, Lösungen schützen, Speichern, ohne Netz spielbar, Hilfen, KI-Figuren, Prüfen) steht im Skill `game-kit`.
