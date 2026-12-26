# Konstruktion der Aufsteckhülsen

![Längsschnitt der Variante mit 0,8 mm Wandstärke](models/section.svg)

Das Modell dient zur Preisabfrage und zur Planung eines Passversuchs. Jede Mühle erhält eine obere Hülse (`upper`) und eine untere (`lower`). Die beiden Mühlen werden hier als baugleich angenommen. Für **ein** Angebot pro Wandstärke sind somit je zwei Stück beider Dateien im selben Variantenordner erforderlich. STEP und STL beschreiben jeweils dasselbe Teil.

## Maße und Annahmen

Alle Maße in mm. Die gemeinsame z-Achse verläuft vom Tisch (z = 0) zum Holzknopf. Die STEP-Dateien bewahren die Einbaulage. Bei einem Import der STL-Dateien ist die Einheit mm zu wählen. Die obere Hülse liegt in den Dateien über der Tischebene. Bei Einzelteilen darf der Fertiger die Bauorientierung frei wählen.

| Größe | Wert | Herkunft |
|---|---:|---|
| Hauptdurchmesser, Halsdurchmesser | 75, 51 | Maßpfeile der Produktzeichnung |
| Gesamthöhe, Durchmesser des Holzknopfs | 207, 38 | Maßpfeile, nur zur Orientierung |
| Höhe Kunststoffrand | ca. 200 | aus der Zeichnung geschätzt |
| Mitte der Drehfuge | 82,5 | aus der Zeichnung geschätzt |
| Beginn und Ende des Schulterbogens | 116, 148 | aus der Zeichnung geschätzt |
| Fußradius | 11 | angenäherter Viertelkreis |
| Radiales Spiel am Zylinder | 0,60 je Seite | Entwurfswert für die Passprobe |
| Freie axiale Fuge | 1,50 | Entwurfswert, z = 81,75 bis 83,25 |
| Oberer Rand | 198 | Entwurfswert mit Abstand zum Auslass |
| Unterer Abschluss | 46° am Fußbogen | Entwurfswert, Boden bleibt offen |
| Wandstärke entlang der Flächennormalen | 0,5 / 0,8 / 1,0 | drei getrennte Alternativen |

An Hals und Körper ergeben sich bei allen Varianten Innendurchmesser von 52,2 und 76,2 mm. Die Abweichung zwischen dem Zeichnungsmaß 75 mm und der ebenfalls kursierenden Angabe 80 mm ist größer als das gewählte Spiel. Ein tatsächlicher Körper von 80 mm passt in **keine** dieser Varianten.

## Kontur

Im meridionalen Schnitt schließen zwei tangential verbundene Kreisbögen die Schulter zwischen den beiden Zylindern. Für den Radiusunterschied Δr = 12 und die Schulterhöhe Δz = 32 beträgt die Summe der beiden Bogenradien (Δz² + Δr²)/(2 Δr) ≈ 48,667. Der erste Bogen erhält 75 % davon. Der gemeinsame Ablenkwinkel beträgt 2 atan(Δr/Δz) ≈ 41,11°. Diese Aufteilung ist eine Näherung an die Silhouette. Sie ist nicht bemaßt.

Konzentrische Kreisbögen liefern konstante Normalabstände. Die Innenkontur liegt 0,6 mm außerhalb des angenommenen Originalprofils. Für die Außenkontur kommt die jeweilige Wandstärke hinzu. Am Fuß und am konvexen Schulterbogen wächst der Radius um den Versatz, am konkaven Halsbogen sinkt er entsprechend. Das Profil wird um die z-Achse rotiert. Die Kanten der offenen Enden sind im CAD scharf. Vor einer tatsächlichen Verwendung sind Kantenbearbeitung und Oberflächenfinish festzulegen.

## Montage und Grenzen

Die obere Hülse wird mit dem weiten Ende zuerst von oben aufgesetzt. Die untere wird von unten aufgeschoben. Die Kontur jeder Hälfte verjüngt sich vom Spalt aus zum jeweiligen Ende. Für das angenommene Grundprofil gibt es dabei keine Hinterschneidung im Einschubweg. Die Fußrundung hält die untere Öffnung über dem Tisch. Die Fuge lässt die Hälften getrennt drehen und zum Befüllen trennen.

Das positive Spiel allein überträgt kein verlässliches Drehmoment. Es gibt bisher **keine integrierte Klemmung, Verdrehsicherung oder Abzugssicherung**. Für eine Passprobe kommen elastische Streifen oder Ringe infrage, deren Dicke, Vorspannung und Halt auf der vorhandenen Oberfläche noch zu bestimmen sind. Beide Hälften müssen auch beim Umdrehen und mit gefüllter Mühle separat halten. Ein Test über einer weichen Unterlage ist vor dem ersten Einsatz sinnvoll. Die gealterte Beschichtung ist keine definierte Klebeverbindung.

Vor Fertigungsfreigabe beide Originale an mehreren Höhen und in zwei senkrechten Richtungen messen. Auch Schulter, Fuß, Rundlauf, Deckel und Auslass überprüfen. Zunächst Teststücke für beide Durchmesser und die Schulter in Kunststoff ausprobieren. Mit dem Fertiger klären, wie die Toleranzen nach dem Entspannen, Entfernen der Stützen und Finish ausfallen. Die Hülsen liegen außen. Ein Kontakt mit dem Mahlgut ist nicht vorgesehen.

## Nachvollziehbarkeit

Mit Python 3.12 und CadQuery 2.7.0 geprüft. Die referenzierten Parameter befinden sich am Anfang von [src/generate.py](src/generate.py).

```sh
python -m pip install -r requirements-cad.txt
python src/generate.py
python src/check_step.py
python src/drawing.py
```

Der Generator überschreibt die entsprechenden Exporte und [models/parts.csv](models/parts.csv). Die STEP-Dateien erhalten beim Erzeugen einen Zeitstempel. Das Skript `check_step.py` öffnet die sechs STEP-Dateien erneut, prüft je einen gültigen Volumenkörper, Außendurchmesser, Spalt, Lage und Stückliste. Sie vergleicht das CAD-Volumen mit einem zweiten Rechenweg über das Integral der versetzten Mantelfläche. Für Zylinder und Kreisbögen ist die Fläche höchstens quadratisch im Abstand, daher genügt die Simpson-Regel zur exakten Integration bis auf Rundungsfehler. Für die Massenabschätzung gilt ρ = 2,68 g/cm³. Die geometrischen Prüfungen belegen weder die Passung am konkreten Original noch die Druckbarkeit.
