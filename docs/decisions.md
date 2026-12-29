# Von der klebrigen Beschichtung zur Passprobe

## Ausgangspunkt

Die Oberflächen zweier flaschenförmiger Salz- und Pfeffermühlen sind nach Jahren fleckig und klebrig. Eine Reinigung mit Seifenlauge brachte keine Besserung. Eine alternde weiche Beschichtung ist plausibel. Das Foto und ein [ähnlicher Erfahrungsbericht](https://www.galaxus.ch/de/s2/questionandanswer/wir-haben-diese-grinder-nun-3-jahre-und-seit-kurzem-hat-sich-die-kunststoffoberflaeche-in-eine-klebr-75614) erlauben keine sichere Materialdiagnose. Die [Pflegehinweise des Herstellers](https://audocph.com/de/products/bottle-grinder-large) sind der Ausgangspunkt für die Reinigung. Aggressive Lösemittel oder ein vollständiges Abschleifen sind wegen des unbekannten Schichtaufbaus keine Voraussetzung für diesen Versuch.

Gesucht war eine angenehm greifbare, reinigbare Oberfläche mit weiterhin nutzbarem Originalmechanismus. Die Form und die vier Punkte auf dem Holzknopf sprechen für den großen Bottle Grinder von MENU / Audo Copenhagen. Die genaue Ausführung beider Exemplare ist nicht bestätigt. Bei der Recherche ließ sich kein passgenauer Ersatzüberzug des Herstellers belegen. Eine Anfrage nach Ersatzgehäusen bleibt eine Option.

## Woher die Form kommt

Die [Produktzeichnung auf Seite 2](https://lab-des.com/upload/iblock/b3f/ej2muf0oqg81a0ospwd3cqbyo7vd3b1n.pdf#page=2) und die vorliegende Skizze liefern die Nennmaße 207 mm Gesamthöhe und 75, 51 sowie 38 mm Durchmesser für Körper, Hals und Knopf. Die abweichenden Angaben 205 und 80 mm in der Produkttabelle können eine Rundung oder eine andere Version widerspiegeln. Diese Frage bleibt offen. Schulter, Fuß und Lage der Fuge wurden angenähert. Alle Annahmen stehen in der [Konstruktionsbeschreibung](../CAD.md).

Es gibt Visualisierungsmodelle bei [TurboSquid](https://www.turbosquid.com/3d-models/menu-bottle-grinders-3d-model-1223146), [CGTrader](https://www.cgtrader.com/free-3d-models/various/various-models/menu-bottle-grinder) und [ArtStation](https://www.artstation.com/marketplace/p/2dkJw/bottle-grinder-by-menu). Ihre Maßhaltigkeit als Passflächen wurde nicht nachgewiesen. Die veröffentlichten Hülsen sind eigenständig als Rotationskörper modelliert. Herstellerbilder, fremde Geometriedaten, private Fotos und Angebotszugänge bleiben außerhalb des Projekts.

## Warum verschiedene Werkstoffe?

- **AlSi10Mg im Metallpulverbett** ermöglicht eine schlanke, steife Hülle. Dünne Wände verringern das geschmolzene Volumen. Die Bauhöhe, Ausrichtung, Stützen, Maschinenzeit, Nacharbeit und Losgröße beeinflussen den Preis ebenfalls. Eine kleinere Schichthöhe erhöht die Anzahl der Schichten. Sie verändert die entworfene Wandstärke nicht. Für die Haptik kommen entgratete Kanten und eine fein gestrahlte oder gebürstete Außenfläche infrage.
- **PLA im Filamentdruck** ist leicht und für die Geometrieprobe kostengünstig. Zwei durchgängige Bahnen und eine ebene Auflage an der Fuge sind zu prüfen. Beim Druck kann das Unterteil dafür umgedreht werden. Für dauerhafte Nutzung sind Temperatur, Stoßempfindlichkeit und Reinigung zu erproben.
- **PETG oder PA12** bleiben Alternativen für die Nutzung nach dem Passversuch. **TPU oder Silikon** können Fertigungstoleranzen ausgleichen. Zu prüfen sind Verdrehung, Staubanhaftung und Reinigbarkeit.
- **Kurze Griffbänder** würden Material sparen, ließen aber Teile der klebrigen Oberfläche frei. Für größere Stückzahlen wäre auch Metalldrücken über einer Form denkbar. Bei vier Einzelteilen ist der Werkzeugaufwand gesondert abzuwägen.

Die erste Flächenabschätzung von rund 420 cm² je Mühle ergab für beide Mühlen bei 0,5 / 0,8 / 1,0 mm Wandstärke grob 113 / 180 / 225 g Aluminium. Der vollständige [CAD-Entwurf](../models/parts.csv) ergibt bei [2,68 g/cm³](https://www.3d-laserdruck.de/wp-content/uploads/2023/11/3D-Laserdruck_Materialdatenblatt_AlSi10Mg-1.pdf) rund 115 / 184 / 231 g. Für die Kaufentscheidung zählt der [Preis für alle vier Teile](../quotes/README.md).

## Vor einer Freigabe

1. Beide Originale getrennt vermessen. Hauptkörper oberhalb und unterhalb der Fuge sowie Hals jeweils in zwei um 90° versetzten Richtungen prüfen. Höhen ab Tisch, Schulterkontur, untere Rundung, Spalt und Rundlauf aufnehmen.
2. Die [Parameter](../src/generate.py) anpassen und die Prüfungen aktualisieren. Erst kurze Ringe mit verschiedenen Innenmaßen und eine Schulterprobe drucken. Das radiale Spiel von 0,60 mm ist ein Ausgangswert.
3. Pro Hälfte einen separaten elastischen Reibschluss erproben. Streifenstärke und Vorspannung festlegen. Das Original darf beim Mahlen nicht durchrutschen. Auch beim Abheben und Umdrehen muss die gefüllte Mühle halten. Über einer weichen Unterlage prüfen.
4. Freies Drehen, Abziehen zum Befüllen, Stand, Reinigung und Abstand zum Auslass kontrollieren. Die Hüllen sollen nur außen am Gehäuse liegen. Kanten glätten und Kontakt mit dem Mahlgut vermeiden.
5. Die korrigierten Modelle neu kalkulieren lassen. Eine digitale Volumenprüfung und die technische Freigabe durch den Fertiger ersetzen den Versuch an beiden realen Mühlen nicht.
