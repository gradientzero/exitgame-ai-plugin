# Versionsgeschichte: escape-game-bilder

Gehört zu `SKILL.md`. Die letzten Stände stehen auch im Kopf des Skills; Anlass und Fundstelle jeder Änderung im Eingriffsprotokoll (`EINGRIFFSPROTOKOLL.md` im Ordner der Skills).

- **v0.6.0** (03.12.2026, gradientzero): Abschnitt „Woher die Bilder kommen“: Bibliothek der Plattform (MCP `list_assets`, `view_asset`, `get_asset_file`), Bildgeneratoren freiwillig, Ablauf ohne Generator mit Zeichenstilen der Bibliothek und Meldung von Lücken (Anlage PLATTFORM.md).
- **v0.5.14** (18.11.2026, Skillprüfung 18.11.2026): eine Liste „Was das Programm im Spielbild zeichnen darf“ (gleich lautend mit Bau und Spielprüfung, mit Mathe-Figuren wie Kreide); Felder zu kleiner Rätsel als Bildteile statt gezeichnet; Helligkeitsprüfung mit Ausnahme für echte Dunkelheit vor dem Lichtmachen, kein eigener Lichtstrahl auf Fundstücken; Bestätigungsbilder erst mit `spiel/bedienung.json`; Kettenzeile und „Offene Lücken“ nachgezogen.
- **v0.5.13**: Pflichtprüfung „Gleiches Ding in allen Ansichten“, größte Ansicht zuerst (Team).
- **v0.5.12**: Nahansicht und Raum zeigen dasselbe Ding (Team-Entscheidung).
- **v0.5.11**: Lehren aus den Bildern des Anspielens (Geometrie, Zählen, drehende Ebenen, Teilflächen).
- **v0.5.10**: Alles im Spielbild ist ein Bild, das Programm zeichnet nur Animationen (Team-Entscheidung).
- **v0.5.9**: Leseansichten (Schriftrolle, Zettel, Buchseite) als Bild der Welt (Team-Entscheidung 18.11.2026).
- **v0.5.8**: Freistellen grauer Dinge, Löcher füllen, Licht angleichen (Finale der Probeseite des Gegentranks).
- **v0.5.7**: Alles im Bild gehört zur Welt: anfassbare Dinge als eigene Bilder in Material und Licht der Szene (Team-Entscheidung 17.11.2026).
- **v0.5.6**: Teile beweglicher Dinge stehen in `storyboard/INTERAKTION.md`.
- **v0.5.5**: Bewegliche Dinge als Teile (Gliederpuppe), Skript `teile_freistellen.py` (Team-Entscheidung „Lebendige Welt“, 16.11.2026).
- **v0.5.4**: Helligkeit ohne KI nachbessern und Ebenen mitziehen, Skizze als einziges Eingangsbild für Platten mit Mindestgröße, Blickpunkt durch Verkleinern und Erweitern, Freistellen eingesetzter Figuren mit SAM, Zuordnung bei mehreren Rechteck-Vorgaben, Nahansichten als eigene Bühnenbilder, lange Werkzeug-Antworten (aus allen Bildern des Gegentranks).
- **v0.5.3**: Felder in eine leere Platte, wenn frei gezeichnete Felder zu klein bleiben; Textflächen und Rechteck-Vorgabe beim Nachmessen; Helligkeitsprüfung; Bestätigungsbilder; Figur-Referenz auf ruhigem Grund (aus der Bestätigung des Stils beim Gegentrank).
- **v0.5.2**: Probebilder neuer Spiele geklärt (Figuren im Probebild, zwei Varianten je Richtung, Vorauswahl gegen Wahl des Teams, Sätze fürs Team), Eichung der Texterkennung ohne Originalbilder, Rohbilder nicht ins Repository, Seitenverhältnis der Modelle (aus den Probebildern des Gegentranks).
- **v0.5.1**: gewählte Probebilder in `bilder/probebilder/gewaehlt/`, Abschnitt `ziele` in `flaechen.json`, Auftragssatz aus PROJEKT.md, Nachzeichnen beim Nachbau entscheidet der Hauptagent, Beispielskripte an Schritt 4.3 angepasst.
- **v0.5**: Übergabe an den Bau über `spiel/bedienung.json`, `bilder/fertig/` und `bilder/flaechen.json`, Ablage ganz unter `bilder/`, Reste des Players entfernt, Anlagen und Beispielskripte statt Projektpfaden, Auftragssatz für das Bildwerkzeug allgemein.
- **v0.4**: Vom eigenen Player gelöst: Spiele werden frei programmiert (Team-Entscheidung 02.11.2026, Bau-Skill escape-game-bau-frei). Vorher Stand 01.11.2026.
- **v0.3** schließt 18 Lücken aus dem zweiten Lauf (alle Bilder Pythagoras Kapitel 1, Eingriffsprotokoll Nr. 3).
- **v0.2** schloss 17 Lücken aus dem ersten Lauf (Probebilder Pythagoras Kapitel 1, Eingriffsprotokoll Nr. 1).
- Entstanden aus den Bildtests A und B vom 31.10.2026 und den gemeinsamen Vorgaben. Erste Erprobung: Probebilder für Pythagoras Kapitel 1.
