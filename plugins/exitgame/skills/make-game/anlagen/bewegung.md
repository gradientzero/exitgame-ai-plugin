# Bewegung bauen (Anhang des Skills make-game)

Nur fürs Bauen. Hier steht, wie man Bewegung und Physik technisch gut umsetzt, wenn sich im Spiel etwas bewegen soll. Ob und wie viel sich bewegt, entscheidet die Person. Code-Vorbild: `beispiele/waage-und-buch.html`; lies es, bevor du Bewegung baust. Allgemeines zu Bühne, Ebenen und flüssiger Bewegung steht in `game-kit/look-and-feel.md`.

## 1. Bewegliche Dinge aus Teilen
- Ein bewegliches Ding besteht aus Teilen (Bilder mit Transparenz) über einem Hintergrund ohne dieses Ding. Beispiel Balkenwaage: Ständer, Balken, zwei Schalen mit Ketten; was in der Schale liegt, ist ein eigenes Teil und bewegt sich mit.
- Dreht sich ein Ding um eine Achse, die aus dem Bild herausführt (eine Kiste kippt nach vorn), reicht ein Bild nicht: Zwischenbilder im selben Licht und Maßstab, kurz übergeblendet. Stauchen oder Strecken eines einzelnen Bildes wirkt unecht.
- Jedes Teil ist ein absolut gesetztes Element, das nur über `transform` (translate, rotate) bewegt wird. Drehpunkte und Anker misst du in den Bildern aus.
- Eine Schleife mit `requestAnimationFrame`, Zeitschritt höchstens 33 ms, zeichnet alle Teile aus dem Zustand der Physik. Kein Neuaufbau der Szene während einer Bewegung oder Geste.
- Die Spiellogik bleibt maßgeblich: Die Physik zeigt, was die Logik festlegt (die Waage steht genau dann waagrecht, wenn die Massen gleich sind).

## 2. Physik nach dem echten Gesetz
Gerade in Mathe- und MINT-Spielen sollte auch die Bewegung richtig rechnen. Nimm die Gleichung des echten Dings, gedämpft, mit Anschlägen.
- **Balkenwaage:** Gleichgewicht bei tan θ = (R − L) / (K + C · (L + R)). K kommt vom Schwerpunkt des Balkens unter dem Drehpunkt, C von den Haken etwas unter dem Drehpunkt; mehr Last macht die Waage träger. Bewegung: θ'' = G · ((R − L) · cos θ − (K + C · (L + R)) · sin θ) / (J + L + R) − d · θ'. Bewährte Werte: K = 65, C = 1,24, G = 9,8, J = 40, d = 1,5 (Massen in Gramm). Anschlag, wo die tiefere Schale aufsetzt, dort ein kleiner Rückprall (θ' · −0,22). Die Schalen hängen als Pendel am Haken; liegt eine Schale auf, pendelt sie nicht.
- Andere Dinge entsprechend: Flüssigkeit steigt mit dem Volumen (Querschnitt des Gefäßes), Fallendes beschleunigt mit der Schwerkraft, Hebel und Zahnräder nach ihrem Verhältnis, Federn nach ihrer Kennlinie.
- Wähle die Konstanten so, dass kleine, für das Rätsel wichtige Unterschiede sichtbar sind und große an den Anschlag gehen. Schreib Gleichung und Konstanten unter den Spielplan in `GAME.md`.

## 3. Dinge, die sich drehen oder aufklappen (Buch, Deckel, Tür, Schublade)
- CSS-3D: Eltern mit `perspective`, die Fläche des Dings mit `rotateX` passend zum Hintergrund gekippt; Teile mit `transform-style: preserve-3d` und `rotateY` um ihre Kante (Buchrücken, Scharnier).
- Seiten wölben sich beim Umblättern: Blatt aus 3–4 ineinander geschachtelten Streifen, jeder dreht ein Stück weiter (Wölbung = sin(π · Fortschritt) · etwa 34°), dazu ein Schatten, der in der Mitte des Umblätterns am dunkelsten ist.
- **Safari (WebKit), Ebenen:** Ebenen, die Bilder gruppieren (eine Figur aus Teilen), bekommen eine feste Größe, etwa die ganze Bühne, statt 0 × 0. Sonst zeichnet Safari ihre Bilder manchmal nicht, und Playwright-WebKit zeigt das nicht.
- **Safari (WebKit), 3D:** `backface-visibility` ist bei geschachteltem 3D unzuverlässig, und Flächen mit nur 1–2 px Abstand werden falsch übereinander gezeichnet. Schalte Vorder- und Rückseite selbst nach dem Winkel um (`visibility`), und ersetze fertig umgeklappte Teile durch einen flachen Ersatz.

## 4. Portionen technisch
Gleich große Portionen liegen bereit, am besten aus einem Vorrat, der nicht ausgeht; zurückgelegte Portionen gehen wieder hinein. Sie gleiten beim Antippen mit kurzer `transition` ins Ziel und folgen danach dessen Bewegung (etwa der schwingenden Schale). Kleine Ziele bekommen eine größere unsichtbare Tippfläche (`::before` mit negativem `inset`).

## 5. Partikel und Effekte (Rieseln, Gießen, Feuer, Dampf, Funken)
- **Rieseln, Gießen:** viele kleine Elemente (oder ein Canvas) mit Schwerkraft, leicht gestreut, verschwinden beim Aufkommen; die Menge im Ziel wächst sichtbar mit. Das Gefäß kippt dabei sichtbar und kehrt danach zurück.
- **Feuer:** Flammenzungen als Bézier-Formen mit Verlauf (unten hellgelb, oben durchsichtig rot), `globalCompositeOperation = 'lighter'`, Höhe aus einer Summe von Sinuswellen (kein Zufallsflimmern); dazu ein warmes Licht als radialer Verlauf mit `mix-blend-mode: screen`, im selben Rhythmus flackernd. Code-Vorbild: Funktionen `flammen` und `fackelSchritt` in `beispiele/probeseite-gegentrank.html`.
- **Glut, Dampf, Rauch, Brodeln:** aufsteigende Funken, die verglühen; weiche, wachsende, verblassende Kreise; Blasen und Tropfen mit Schwerkraft. Code-Vorbild: `kesselStimmung`, `kochen` im selben Beispiel.
- **Glitzer und Lichtblitz:** radialer Verlauf mit `screen`, Ringe, aufsteigende Glitzerteilchen.
- Grenzen: höchstens etwa 400 Teilchen zugleich, Effekte nur in der sichtbaren Szene, nichts liegt auf Tippflächen; auf dem iPad prüfen, dass es flüssig bleibt.

## 6. Ziehen, Ablegen, Antippen
- Pointer Events mit `setPointerCapture`, Maus und Finger gleich. Ab 8 Bühnenpunkten Weg ist es Ziehen, sonst Antippen.
- Ablageziele, die sich bewegen (eine schwingende Schale): Treffer gegen die aktuelle Lage, nicht gegen die Ruhelage.
- Während sich etwas bewegt, bleiben die anderen Dinge und die Bedienleiste bedienbar; gesperrt ist nur, was sich gerade bewegt.

## 7. Prüfen
- Je bewegtem Ding ein Browser-Test, der die Physik misst. Beispiel Waage: gleiche Massen → 0°; Ausschlag wächst mit der Differenz; bei gleicher Differenz und mehr Gesamtlast kleiner; große Differenz → Anschlag.
- Je Bewegung Bildschirmfotos am Anfang, in der Mitte und am Ende, in WebKit und Chromium, und ansehen (durchscheinende Rückseiten, falsche Reihenfolge, Teile, die nicht aneinanderpassen).
- Berührpunkte: Wo ein Ding ein anderes fasst, trägt oder füllt (Haken in der Schlaufe, Schlüssel im Schloss), miss die Punkte in den Bildern aus (Alphakanal), lege sie als Konstanten fest und prüfe im Bildschirmfoto der Mitte der Bewegung, dass sie sich berühren: kein Abstand, kein Durchdringen.
- Ziehen mit Maus und Finger, auch während sich etwas bewegt.
