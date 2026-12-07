# Anhang: Bewegung bauen (zum Skill escape-game-bau-frei, Stand v0.5.21)

Gilt für jedes Ding, das die Szenenliste mit `bewegung` beschreibt, und für jedes Ding, das sich in der echten Welt bei der Handlung bewegen würde (gemeinsame Vorgaben, „Ton und Bewegung“). Vorbild ist die Probeseite des Gegentranks vom 16.11.2026, die das Team so freigegeben hat („genau so“): `beispiele/waage-und-buch.html` in diesem Ordner. Lies sie, bevor du Bewegung baust, und übernimm ihre Muster für Bewegung und Physik; der gezeichnete Seitenblock des Buchs ist überholt (im Spiel ein Bild, Team-Entscheidung 18.11.2026). Die Bilder dazu liefert der Bilder-Schritt als Teile (Bilder-Skill, Abschnitt „Bewegliche Dinge“).

## 1. Gliederpuppe statt fertiger Bilder
- Ein bewegliches Ding besteht aus Teilen (Bilder mit Transparenz) über einem Hintergrund ohne dieses Ding. Beispiel Balkenwaage: Ständer, Balken, zwei Schalen mit Ketten; Gewichte und Kraut liegen als eigene Teile in der Schale und bewegen sich mit ihr.
- Dreht sich ein Ding oder eine Figur um eine Achse, die aus dem Bild herausführt (ein Krokodil wälzt sich auf den Rücken, eine Kiste kippt nach vorn), reicht ein Bild nicht: Der Bilder-Schritt liefert Zwischenbilder (etwa auf der Seite, halb gedreht) im selben Licht und Maßstab, das Programm blendet sie kurz über und lässt den Körper sich leicht heben und schwer aufsetzen. Stauchen oder Strecken eines einzelnen Bildes wirkt unecht (Team, 17.11.2026).
- Jedes Teil ist ein absolut gesetztes Element, das nur über `transform` (translate, rotate) bewegt wird. Drehpunkte und Anker kommen aus `flaechen.json` (`teile`).
- Eine Schleife mit `requestAnimationFrame`, Zeitschritt höchstens 33 ms, zeichnet alle Teile aus dem Zustand der Physik. Kein Neuaufbau der Szene während einer Bewegung oder Geste.
- Die Logik bleibt die Quelle der Wahrheit (Abschnitt „Aufbau des Codes“). Die Physik ist Darstellung: Sie zeigt, was die Logik festlegt, und muss mit ihr übereinstimmen (die Waage steht genau dann waagrecht, wenn die Logik gleiche Massen hat).

## 2. Physik nach dem echten Gesetz
Ein Mathe- und MINT-Spiel rechnet auch in der Bewegung richtig. Nimm die Gleichung des echten Dings, gedämpft, mit Anschlägen, nicht „ganz rauf oder ganz runter“.
- **Balkenwaage:** Gleichgewicht bei tan θ = (R − L) / (K + C · (L + R)). K kommt vom Schwerpunkt des Balkens unter dem Drehpunkt, C von den Haken etwas unter dem Drehpunkt. Mehr Last macht die Waage träger. Bewegung: θ'' = G · ((R − L) · cos θ − (K + C · (L + R)) · sin θ) / (J + L + R) − d · θ'. Werte der Probe: K = 65, C = 1,24, G = 9,8, J = 40, d = 1,5 (Massen in Gramm). Anschlag, wo die tiefere Schale auf dem Tisch aufsetzt, dort ein kleiner Rückprall (θ' · −0,22). Die Schalen hängen als Pendel am Haken und werden von dessen Beschleunigung angestoßen; liegt eine Schale auf, pendelt sie nicht.
- Andere Dinge entsprechend: Flüssigkeit steigt mit dem Volumen (Querschnitt des Gefäßes), Gefallenes beschleunigt mit der Schwerkraft, Hebel und Zahnräder nach ihrem Verhältnis, Federn nach ihrer Kennlinie.
- Wähle die Konstanten so, dass kleine, für das Rätsel wichtige Unterschiede sichtbar sind und große an den Anschlag gehen. Schreib die Gleichung und die Konstanten in `BERICHT.md`.

## 3. Dinge, die sich drehen oder aufklappen (Buch, Deckel, Tür, Schublade)
- CSS-3D: Eltern mit `perspective`, die Fläche des Dings (etwa das schräge Lesepult) mit `rotateX` so gekippt, dass sie zum Hintergrund passt; Teile mit `transform-style: preserve-3d` und `rotateY` um ihre Kante (Buchrücken, Scharnier).
- Seiten wölben sich beim Umblättern: Blatt aus 3–4 ineinander geschachtelten Streifen, jeder Streifen dreht ein Stück weiter (Wölbung = sin(π · Fortschritt) · etwa 34°), dazu ein Schatten, der in der Mitte des Umblätterns am dunkelsten ist. Erst schnell, die letzten Seiten langsamer, dann bleibt das Buch auf der richtigen Seite liegen.
- Ein geschlossenes Buch liegt mittig; beim Aufklappen gleitet es so, dass die offene Doppelseite mittig liegt.
- **Safari (WebKit):** `backface-visibility` ist bei geschachteltem 3D unzuverlässig, und Flächen mit nur 1–2 px Abstand werden falsch übereinander gezeichnet. Schalte Vorder- und Rückseite selbst nach dem Winkel um (`visibility`), und ersetze Teile, die fertig umgeklappt liegen, durch einen flachen Ersatz (Teil ausblenden, Seitenblock mit gleichem Inhalt zeigen).

## 4. Bereitliegende Portionen statt Schütten oder Werkzeug
Freies Schütten (Halten, unsichtbare Menge) und ein Löffel, der aus dem Nichts kam, waren auf der Probeseite beide zu verwirrend (Team, 17.11.2026). Welche Handlung gilt, steht in `storyboard/INTERAKTION.md` nach Muster M2 des Skills escape-game-interaktion; hier steht nur die Technik. Mengen liegen als gleich große Portionen sichtbar bereit, am besten aus einem offenen Vorrat, der nie ausgeht (Gegentrank: Krauthaufen auf einem Brett mit Schild). Gibt es genau ein Ziel und ist die Folge umkehrbar (eine Waagschale), lässt Antippen eine Portion hineingleiten (kurze `transition`, danach folgt sie der schwingenden Schale); gibt es mehrere Ziele (zwei Schalen), zieht man sie dorthin, und Antippen auf dem Tisch lässt sie nur kurz hüpfen. Was etwas verbraucht oder verdirbt (Kraut in den Kessel), geht nur durch Ziehen. In der Schale antippen schickt eine Portion an ihren Platz bzw. in den Vorrat zurück. Mehrere Portionen in der Schale: drei unten, darüber versetzt. Kleine Ziele bekommen eine größere unsichtbare Tippfläche (`::before` mit negativem `inset`). Nichts taucht aus dem Nichts auf.

## 5. Rieseln, Gießen, Funken (Partikel)
- Viele kleine Elemente (oder ein Canvas) mit Schwerkraft, leicht gestreut, verschwinden beim Aufkommen. Die Menge auf dem Ziel wächst sichtbar mit (Häufchen größer, Füllstand höher), zum Schluss langsamer, damit man das Einpendeln sieht.
- Das Gefäß kippt dabei sichtbar (etwa 60°) und kehrt danach an seinen Platz zurück.

## 5a. Stimmung und Höhepunkte (Vorlagen)
Umsetzung der Tabellen „Stimmung je Szene“ und „Höhepunkt je Lösung“ aus `INTERAKTION.md` (gemeinsame Vorgaben, „Stimmung und Höhepunkte“). Code-Vorbild: `beispiele/probeseite-gegentrank.html` (Funktionen `flammen`, `fackelSchritt`, `kesselStimmung`, `kochen`, Funken in der Kellertreppe). **Nur Bewegung und Ablauf übernehmen; Porträtsätze, Kreidetafel und gezeichnete Dinge (Glasglocke, Becher, Steinkreis, Schriftrolle) sind überholt** (Stand der Datei: 17.11.2026; Team-Entscheidungen 18.11.2026). Was das Programm zeichnen darf, steht in der Liste im Skill (Grundregeln, „Was das Programm im Spielbild zeichnen darf“).
- **Feuer und Fackel:** Flammenzungen als Bézier-Formen mit Verlauf (unten hellgelb, oben durchsichtig rot), mit `globalCompositeOperation = 'lighter'`, Höhe aus einer Summe von Sinuswellen verschiedener Frequenz (kein Zufallsflimmern); für eine Fackel auf einer eigenen kleinen Fläche über dem Fackelkopf; dazu ein warmes Licht als radialer Verlauf mit `mix-blend-mode: screen`, dessen Deckkraft im selben Rhythmus flackert; ab und zu ein Funke und ein Rauchfaden.
- **Glut:** einzelne Funken steigen langsam aus dem Feuer und verglühen (wenige je Sekunde, beim Kochen viele).
- **Dampf und Rauch:** weiche, wachsende, verblassende Kreise, die langsam aufsteigen und seitlich treiben; Dampf hell, Rauch grau; Menge hängt am Zustand (ruhig, köchelnd, fertig).
- **Brodeln und Spritzer:** Blasen auf der Oberfläche, Tropfen in der Farbe der Flüssigkeit, die hochspritzen und zurückfallen (Schwerkraft).
- **Glitzer und Licht für einen Höhepunkt:** kurzer Lichtblitz (radialer Verlauf, `screen`), Ringe auf der Oberfläche, Säule aus Glitzerteilchen, die nach oben schießen; danach leiser Nachklang (gelegentliches Glitzern).
- Grenzen: höchstens etwa 400 Teilchen zugleich, Effekte laufen nur in der sichtbaren Szene, nichts liegt auf Tippflächen; prüfe auf dem iPad, dass das Bild flüssig bleibt.

## 6. Ziehen, Ablegen, Antippen
- Pointer Events mit `setPointerCapture`, Maus und Finger gleich. Ab 8 Bühnenpunkten Weg ist es Ziehen, sonst Antippen.
- Ablageziele bewegen sich mit (eine Schale, die gerade schwingt): Treffer gegen die aktuelle Lage, nicht gegen die Ruhelage.
- Nichts verschwindet oder verwandelt sich von selbst (gemeinsame Vorgaben); ausgenommen sind Hilfen in der Welt nach Szenenliste (ein Stein rastet ein, ein Zettel fällt). Was abgelegt ist, bleibt liegen, bis das Team es nimmt. Ins Inventar kommt nur Mitnehmbares (gemeinsame Vorgaben, Bedienung 8); das Team nimmt es selbst, durch Antippen (es fliegt sichtbar hinein) oder durch Ziehen in die Leiste, beides bei jedem mitnehmbaren Ding; im Platz steht, was es ist, mit Menge und Einheit.

## 7. Dauer und Warten
- Antworten auf Handlungen meist unter 1,5 s, besondere Momente (Buch aufschlagen, Tür öffnet sich) bis etwa 3 s. Sie beginnen sofort (Höhepunkt ohne Warten). Die Bedienung bleibt währenddessen frei: Gesperrt sind nur die Dinge, die sich gerade bewegen; Bedienleiste, Inventar und andere Dinge bleiben bedienbar.

## 8. Prüfen
- Je bewegtem Ding ein Browser-Test, der die Physik misst, und eine Tabelle in `BERICHT.md`. Beispiel Waage: gleiche Massen → 0°; Ausschlag wächst mit der Differenz; bei gleicher Differenz und mehr Gesamtlast kleiner; große Differenz → Anschlag. Gemessen in der Probe: 50 g gegen nichts 12,2° (Anschlag), 50 g gegen 25 g 9,0°, 50 g gegen 35 g 5,0°.
- Je Bewegung Bildschirmfotos am Anfang, in der Mitte und am Ende, in WebKit und Chromium, und ansehen (durchscheinende Rückseiten, falsche Reihenfolge, Teile, die nicht aneinander passen).
- Berührpunkte genau: Wo ein Ding ein anderes fasst, trägt oder füllt (Haken in der Schlaufe, Schlüssel im Schloss, Strahl im Becher, Mütze auf dem Kopf), miss die Punkte in den Bildern aus (Alphakanal, Zeilen- oder Spaltenprofil), lege sie als Konstanten fest und prüfe im Bildschirmfoto der Mitte der Bewegung, dass sie sich berühren: kein Abstand, kein Durchdringen. Bewegen sich beide zusammen, mit derselben Verschiebung (Team, 17.11.2026: „solche Details sollen vernünftig funktionieren“).
- Ziehen mit Maus und mit Finger, auch während sich etwas bewegt (Abschnitt „Darstellung“: Neuzeichnen unterbricht keine Geste).
