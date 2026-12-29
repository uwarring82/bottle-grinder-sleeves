# Bottle Grinder Sleeves

Zwei klebrige Gewürzmühlen sollen wieder angenehm in der Hand liegen. Ein Paar abnehmbarer Hülsen pro Mühle lässt das vorhandene Mahlwerk, den Holzknopf und die Drehfuge frei. Der Entwurf orientiert sich am großen Bottle Grinder von MENU / Audo Copenhagen. Es handelt sich um ein unabhängiges Reparaturprojekt.

**Erster CAD-Entwurf für Preisabfragen und Passversuche.** Vor einer Fertigung beide Mühlen vermessen. Die Zeichnung nennt 75 mm Körperdurchmesser, die Produktangabe 80 mm. Die aktuellen Hülsen haben 76,2 mm Innendurchmesser. Bei einem 80-mm-Körper passt keine der Varianten. Außerdem ist die Sicherung gegen Verdrehen und Abrutschen noch zu erproben.

[**PLA-Vergleich und 3DZelle**](quotes/germany.md) · [Aluminiumangebote](quotes/README.md) · [Konstruktion](CAD.md) · [Reparatur und Alternativen](docs/decisions.md) · [Geometrieprüfungen](checks/README.md)

![Längsschnitt der beiden Hülsen mit 0,8 mm Wandstärke und geschätzter Kontur](models/section.svg)

## Vier Teile pro Satz

Eine Zeile auswählen und je zwei Unter- und Oberteile verwenden. STEP und STL bilden dieselben Konturen ab. Für STL als Einheit Millimeter wählen.

| Wand | Unterteil × 2 | Oberteil × 2 | AlSi10Mg | PLA | Volumen pro Satz |
|---|---|---|---:|---:|---:|
| 0,5 mm | [STEP](models/0.5mm/lower-0.5mm.step) · [STL](models/0.5mm/lower-0.5mm.stl) | [STEP](models/0.5mm/upper-0.5mm.step) · [STL](models/0.5mm/upper-0.5mm.stl) | 114,60 g | 53,02 g | 42,76 cm³ |
| 0,8 mm | [STEP](models/0.8mm/lower-0.8mm.step) · [STL](models/0.8mm/lower-0.8mm.stl) | [STEP](models/0.8mm/upper-0.8mm.step) · [STL](models/0.8mm/upper-0.8mm.stl) | 184,29 g | 85,27 g | 68,76 cm³ |
| **1,0 mm** | [STEP](models/1.0mm/lower-1.0mm.step) · [STL](models/1.0mm/lower-1.0mm.stl) | [STEP](models/1.0mm/upper-1.0mm.step) · [STL](models/1.0mm/upper-1.0mm.stl) | **231,13 g** | **106,94 g** | **86,24 cm³** |

## Lässt sich das Paar für 100 € nachrüsten?

Ein erster Passversuch mit **1,0 mm PLA** erscheint sinnvoll. Die Gewichtsschätzung für den gesamten Satz bei 3DZelle ergibt 35,86 € mit Versand. Den aktuellen Stand der [konkreten Preisanfrage](quotes/germany.md) dokumentieren wir getrennt von dieser Schätzung.

| Wand | Unionfab Alu ohne Versand¹ | PCBWay Alu mit Versand¹ | 3DZelle PLA mit Versand² |
|---|---:|---:|---:|
| 0,5 mm | 63,20 € | 76,65 € | 26,99 € |
| 0,8 mm | 101,25 € | 117,48 € | 30,01 € |
| 1,0 mm | 127,07 € | 143,43 € | 35,86 € |

¹ Aus dateibasierten Sofortpreisen in USD, umgerechnet mit angenommenen 19 % Steuer, ohne sonstige Einfuhr- oder Servicegebühren. Nur 0,5 mm bleiben in dieser Rechnung bei Aluminium unter 100 €. Gerade dort bestehen Bedenken zur Druckbarkeit.  
² Tarifschätzung aus CAD-Volumen und beispielhafter Dichte. Alle Preise für einen Satz, jeweils vor einer technischen Freigabe.

## Reproduzieren

Die [CAD-Anleitung](CAD.md) erklärt die Parameter und die Prüfungen der STEP-Dateien mit CadQuery. Die [Netzprüfung](checks/README.md) kontrolliert die unabhängigen STL-Exporte. Die [Stückliste](models/parts.csv), [Online-Kalkulationen](quotes/calculators.csv) und [PLA-Schätzungen](quotes/pla-estimates.csv) erlauben eigene Vergleiche.

Mit `node tools/check_prices.mjs` lassen sich die Preispositionen und die Summen aus den CSV-Dateien ohne zusätzliche Pakete prüfen. Die Prüfung kontrolliert die Arithmetik und ruft keine Auftragssysteme auf.
