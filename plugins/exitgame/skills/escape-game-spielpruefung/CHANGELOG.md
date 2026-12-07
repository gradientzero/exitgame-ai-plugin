# Versionsgeschichte: escape-game-spielpruefung

Gehört zu `SKILL.md` und seinen Anhängen. Die letzten Stände stehen auch im Kopf des Skills; Anlass und Fundstelle jeder Änderung im Eingriffsprotokoll (`EINGRIFFSPROTOKOLL.md` im Ordner der Skills).

- **v0.5.0** (03.12.2026, gradientzero): Code-Spiele im Exit-Game Editor (Anlage PLATTFORM.md): `dist/` = ausgelieferte Dateien von `spiel/`, `dist-test/` = lokale Vorschau; Stand über Commit, Hash über `spiel/` und `versionId`; Spiel-Doktor statt Build; zweite Antwort-Prüfstelle ist die Vorschau (Plattform-Prüfung) statt Prüfsummen; Rollenbeschreibungen in `characters.json`; Testlink = Vorschau der unveröffentlichten Version, geprüft mit `get_version_status`.
- **v0.4.11** (18.11.2026, Skillprüfung 18.11.2026): helfende Figur ohne Angebot und Leuchten, Fenster leer, ohne Netz erst „Hilfe zeigen“ (Soll in KI-Figuren, R5, R9, Warte-Team); neue Prüfpunkte: Hilfefigur schweigt ungefragt (R4, R6), „Neu starten“, Abschluss mit Zeit, neuer Stand löscht alten, Spielzeit erst nach dem Intro (R1), Startablauf mit Intro und Untertiteln (R4, R8, R2; `.vtt` als erlaubte Ausnahme), Grundsätze der Handlungen und Inventarregeln (R4), Einheitlichkeit und Helligkeit (R7); R4 bekommt einen vom Prüfleiter erzeugten Auszug aus `INTERAKTION.md` ohne Lösungen, die Ziel- und Endzeilen prüft R2; eine Liste „Was das Programm im Spielbild zeichnen darf“ (gleich lautend mit Bau und Bilder); Grenze „Handlungsrätsel“; Kurzprüfung: R4 bei geänderten Handlungen, Kurzprüfungen nur für behobene Punkte; Bau lässt vor der finalen Vollprüfung seine Prüfungen 1–5 laufen; Kapitelzeile im eigenen Streifen; Versionsangaben der Anhänge nachgezogen.
- **ohne eigene Nummer** (18.11.2026, Eingriffsprotokoll Nr. 64 und 72): R4 prüft „Nichts vom Programm gezeichnet“ und „Gleiches Ding in allen Ansichten“ (Team-Entscheidungen 18.11.2026).
- **v0.4.10**: Die erste Prüfung ist die finale Vollprüfung mit Testlink und Video, erst wenn das Team beim Anspielen zufrieden ist; in den Anspielrunden keine Kurzprüfungen (Team-Entscheidung 18.11.2026).
- **v0.4.9**: R4 spielt jede Handlung gegen `storyboard/INTERAKTION.md` durch.
- **v0.4.8**: R4 prüft Inventar und klare Handlungen (Team-Entscheidungen 17.11.2026).
- **v0.4.7**: R4 prüft „keine Texteinblendungen“ (Team-Entscheidung 16.11.2026).
- **v0.4.6**: R4 prüft die lebendige Welt, R3 die Physik der Bewegungen (Team-Entscheidung 16.11.2026).
- **v0.4.5**: R3 prüft Anzeigen auf Mathezeichen und Zahlen ohne Bezug, R4 die sichtbare Lösung ohne Ton (Team-Entscheidungen 16.11.2026).
- **v0.4.4**: Die erste Vollprüfung läuft erst nach dem Anspielen durch das Team (Team-Entscheidung 16.11.2026).
- **v0.4.3**: Breitensuche mit `kernSchluessel(stand)`, wenn der Bau ihn exportiert.
- **v0.4.2**: Grundregeln des Hilfen-Skills (Team-Entscheidung 16.11.2026) als Maßstab für R5 und R6, neue Spielmomente in R6 Teil A, Frist-Uhr in R5 Teil A, Hilfen ohne Netz mit Hilfe auf Wunsch.
- **v0.4.1**: Tor als Rätsel und dokumentierte Grenze, `spiel/testwerte.json` und `pruefsummen.json`, `await` bei `pruefsumme`, `braucht` für R1, `ki/rollen.json` für R6, Testlink vom Bau, Namen der Prüfordner, gewählte Probebilder, Hilfe-Uhr bei unsichtbarem Spiel (Team-Entscheidung 15.11.2026).
- **v0.4**: Ordner `spiele/<id>/` mit `geheim.json`, erste Prüfung als Vollprüfung, Testhilfe-Funktionen und `normalisiere`/`pruefsumme` des Bau-Skills, Freischaltungen nach der Szenenliste statt `nach`/`abschluss`, Lösungsstufe als dokumentierte Grenze, Ausnahmen bei Mindestmaßen und Bedientexten, dauerhafte Ablage der Berichte, allgemeine Regeln vor den Beispielen für Claude.
- **v0.3**: umgebaut auf frei programmierte Spiele nach dem Bau-Skill `escape-game-bau-frei` (Team-Entscheidung 02.11.2026): R1 nutzt die Prüfskripte des Baus und eigene Skripte über `logik.js` und `window.__spiel`; der geprüfte Stand ist ein Commit mit einem Hash über `dist/`.
- **v0.2**: 26 Lücken der ersten Kurzprüfung (`pythagoras-k1`) geschlossen.
- **v0.1**: neu geschrieben aus dem Maßstab.
