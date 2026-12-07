# Versionsgeschichte: escape-game-bau-frei

Gehört zu `SKILL.md`. Die letzten Stände stehen auch im Kopf des Skills; Anlass und Fundstelle jeder Änderung im Eingriffsprotokoll (`EINGRIFFSPROTOKOLL.md` im Ordner der Skills).

- **v0.6.1** (04.12.2026, gradientzero): Spielstand mit aktueller Szene, Start in der gespeicherten Szene; `tests/playthrough.json` spielt das ganze Spiel, mit einer Szenenmarke `{ "scene": … }` je Szene (Szenensprung im KI-Studio, Spiel-Doktor 1.2.0).
- **v0.6.0** (03.12.2026, gradientzero): Code-Spiel für den Exit-Game Editor statt eigener Web-App (Anlage PLATTFORM.md): `spiel/` ist das Paket nach dem Skill `make-game`, kein Build, `dist/` und `dist-test/` entfallen; Antworten nur in `puzzles.json` (Plattform prüft, `unlock` statt AES je Freischaltung), keine Prüfsummen, kein `geheim.json`; Hilfen als `hints`; KI-Figuren über `characters.json` und `game.ai.chat`; Speichern, Neustart und Abschluss über das SDK; Protokoll über die Statistik der Plattform und eigene Ereignisse; Testhilfe nur im Modus `preview`; Testlink = unveröffentlichte Version; Prüfungen mit Spiel-Doktor und Vorschau; Klänge auch aus der Bibliothek.
- **v0.5.21** (18.11.2026, Skillprüfung 18.11.2026): helfende Figur spricht nie ungefragt, Fenster öffnet leer, ohne Netz erst „Hilfe zeigen“, kein Hilfe-Angebot in `ziele()`; eine Liste „Was das Programm im Spielbild zeichnen darf“ (mit Mathe-Figuren wie Kreide), Probeseiten-Code nur für Bewegung und Ablauf; Bau-Kennung eindeutig; Untertitel als `.vtt`; Festwerden nach Gebrauch; Fehlversuch mit echter Folge; Hilfen in der Welt als Ausnahme; Grenze „Handlungsrätsel“ in Prüfung 4 und Bericht; vor der finalen Vollprüfung einmal Prüfungen 1–5, in den Anspielrunden auch keine Regelprobe und kein Verratstest; Start-Check mit Seite-an-Seite-Fotos; neues `intro.mp4` mit Spielmusik aus Schritt 7b übernehmen; `wartender_satz` nur auf Frage; `bedienung.json` vor den Bestätigungsbildern. Anhang Bewegung: Portionen nach M2, zwei Wege ins Inventar, Hinweis zum Code-Vorbild.
- **v0.5.20** (18.11.2026): Start mit Intro-Video (Team).
- **v0.5.19**: Zustand eines Dings in allen Ansichten (Team).
- **v0.5.18**: Spielstand gilt nur für denselben Bau, neuer Stand startet von vorn (Team-Entscheidung).
- **ohne eigene Nummer** (18.11.2026, Eingriffsprotokoll Nr. 67): Abschluss zeigt die gebrauchte Spielzeit, nie die Restzeit (Team-Entscheidung).
- **v0.5.17**: Nichts vom Programm gezeichnet außer Animationen (Team-Entscheidung).
- **v0.5.16**: Vom Programm gezeichnete Stoffe wie echt; Höhepunkt sofort (Anspielen des Gegentranks, Runde 2).
- **v0.5.15**: „Neu starten“ im Menü, Spielstand mit Version (Team-Entscheidung 18.11.2026).
- **v0.5.14**: Anspielrunden ohne Prüfläufe, nur Start-Check (Team-Entscheidung 18.11.2026).
- **v0.5.13**: Bildebenen mit fester Größe (Safari).
- **v0.5.12**: Alles im Bild gehört zur Welt, keine glatten Programmflächen im Spielbild (Team-Entscheidung 17.11.2026).
- **v0.5.11**: Handlungen genau nach `storyboard/INTERAKTION.md`, Code der Probeseite darf übernommen werden.
- **v0.5.10**: Inventar mit 4 Plätzen ohne Blättern, nur Mitnehmbares; Notizbuch nur zum Schreiben; klare Handlungen (Team-Entscheidungen 17.11.2026).
- **v0.5.9**: Keine Texteinblendungen (Team-Entscheidung 16.11.2026).
- **v0.5.8**: Lebendige Welt mit Bewegung nach echter Physik, Anhang `anhang-bewegung.md` und Beispiel `beispiele/waage-und-buch.html` (Team-Entscheidung 16.11.2026).
- **v0.5.7**: Lösung sichtbar ohne Ton, Bildschirmvergleich vorher/nachher; Mathezeichen nur in ihrer Bedeutung (Team-Entscheidungen 16.11.2026).
- **v0.5.6**: Neuzeichnen unterbricht keine laufende Geste (aus dem Anspielen des Gegentranks).
- **v0.5.5**: Protokoll für die Lehrkraft wird nicht angezeigt (aus dem Anspielen des Gegentranks).
- **v0.5.4**: Einheitenzeichen in fachlicher Schreibweise auch bei Großbuchstaben-Schriften; Bilder ohne Lösungsinhalt unverschlüsselt (aus dem Bau des Gegentranks, Runde 2).
- **v0.5.3**: `kernSchluessel(stand)` für die Breitensuche, Grenze bei Handlungsrätseln, Klänge und Musik per KI (Team-Entscheidungen 16.11.2026; aus dem Bau des Gegentranks).
- **v0.5.2**: Frist-Uhren halten bei verdecktem Spiel an (Team-Entscheidung 16.11.2026); Spielzustand der KI nach den Grundregeln des Hilfen-Skills; Hilfen ohne Netz mit Hilfe auf Wunsch erst nach Antippen.
- **v0.5.1**: Tor als Rätsel mit unverschlüsseltem Inhalt dahinter, `spiel/testwerte.json` und `pruefsummen.json`, `einrichten` und asynchrone `pruefsumme`, interner Testlink vom Bau, Abschnitt `ziele` in `flaechen.json`, Team-Entscheidungen vom 15.11.2026 (Hilfe-Uhr hält bei unsichtbarem Spiel an, Sprachwahl, Lösungsstufe, Mauszeiger).
- **v0.5**: Ordner und git nach dem Skill escape-game-gesamt, `geheim.json` und Hash-Befehl für den wiederholbaren Bau, Übergabe der Bilder, Kennungen, Ausleseschutz mit Sammelschlössern, Hilfen und Lösungsstufe, KI-Urteil, Sprache und Verhalten der KI-Figuren ohne Netz, Protokoll und Spielzeit nach den Team-Entscheidungen, Mauszeiger, Sprachwahl nur bei mehreren Sprachen.
