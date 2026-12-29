# Preisvergleich für zwei Mühlen

Alle Preise beziehen sich auf **vier Hülsen derselben Wandstärke**. Je zwei Exemplare von `lower` und `upper` bilden einen Satz. Die drei Wandstärken sind Alternativen. Es wurde keine Fertigung ausgelöst.

**[Deutsche Anbieter, PLA und Anfrage bei 3DZelle](germany.md)** · [CAD-Stand der Preisabfrage](https://github.com/uwarring82/bottle-grinder-sleeves/tree/9ed13ac7f3b028326e0934ae597379f96d4acec0/models) · [Stückliste](../models/parts.csv)

## Aluminium im Laserschmelzverfahren

Am 26.12.2026 wurden die beiden STEP-Dateien je Variante in den Online-Kalkulatoren von [Unionfab](https://order.unionfab.com/upload_model) und [PCBWay](https://www.pcbway.com/rapid-prototyping/manufacture/?type=2) mit je zwei Exemplaren kalkuliert. Die Beträge sind abgelesene Sofortpreise in USD vor Steuern und Einfuhrabgaben. Eine verbindliche Zusage zur Fertigbarkeit steht aus. Die Rechnerlinks öffnen jeweils einen neuen Vorgang. In der [Abschrift der Preispositionen](calculators.csv) steht jede Teilsumme für zwei Stück. Ein leeres Versandfeld bedeutet unbekannte Kosten.

| Wand | Unionfab Fertigung | PCBWay Fertigung | PCBWay Versand DE | PCBWay mit Versand |
|---|---:|---:|---:|---:|
| 0,5 mm | 56,80 $ | 63,10 $ | 5,79 $ | 68,89 $ |
| 0,8 mm | 91,00 $ | 98,77 $ | 6,81 $ | 105,58 $ |
| 1,0 mm | 114,20 $ | 121,54 $ | 7,37 $ | 128,91 $ |

- Unionfab, [AlSi10Mg](https://www.unionfab.com/materials/slm/aluminum-alsi10mg), SLM, Economy, Standard Finish und Standard Inspection. Angezeigte Fertigungszeit 5–9 Tage. Versand offen.
- PCBWay, Aluminium AlSi10Mg, Metallic SLM, 3–4 Arbeitstage Fertigung und Global Direct Shipping nach Deutschland mit 6–10 Arbeitstagen Transport. Die [SLM-Richtlinie](https://www.pcbway.com/rapid-prototyping/3d-printing/3d-printing-SLM.html) nennt 1 mm Mindestwand. Ein angezeigter Preis für dünnere Wände lässt die spätere Prüfung offen.

### Was bleibt vom 100-€-Budget?

Für den Vergleich am Abfragetag gilt der [EZB-Referenzkurs vom 24.12.2026](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html) von 1,0695 USD je Euro. Die folgende Szenariorechnung setzt [19 %](https://www.gesetze-im-internet.de/ustg_1980/__12.html) auf die jeweils bekannten Kosten an. Die Rechnung lautet USD-Zwischensumme × 1,19 / 1,0695. Weitere Einfuhrabgaben, Zustellgebühren, Zahlungsaufschläge, Sonderfinish und etwaige Konstruktionsänderungen bleiben offen.

| Wand | Unionfab ohne Versand, mit 19 % | PCBWay mit Versand und 19 % | Unionfab-Prüfung der STEP-Dateien |
|---|---:|---:|---|
| 0,5 mm | 63,20 € | 76,65 € | Warnung bei beiden Teilen |
| 0,8 mm | 101,25 € | 117,48 € | Warnung am Oberteil |
| 1,0 mm | 127,07 € | 143,43 € | Beide Teile unauffällig |

Nur 0,5 mm bleiben in dieser Rechnung unter 100 €. Gerade dort ist das Fertigungsrisiko am höchsten. Bei 1 mm entspricht der reine Fertigungsbetrag von Unionfab rund 106,78 € für beide Mühlen.

### Einfluss des Dateiformats

Der automatische Test von Unionfab verwendete eine Grenze von 0,50 mm. Beim STEP-Import meldete er für die untere und obere 0,5-mm-Hülse lokale Werte von 0,494 und 0,339 mm, für die obere 0,8-mm-Hülse sogar 0,341 mm. Das steht im Widerspruch zur analytischen Konstruktion mit konstantem Normalabstand und zur [separaten Prüfung der STL-Netze](../checks/stl_parts.csv). Beispielsweise beträgt der kleinste abgetastete Wert am oberen 0,8-mm-Netz 0,7963 mm.

Eine mögliche Ursache ist die interne Umwandlung der STEP-Datei in ein gröberes Netz. Für die obere 0,8-mm-Hülse zeigte der Konfigurator 77,80 × 77,23 mm in der Querebene und 18.514,02 mm³. Im CAD hat der kreisrunde Querschnitt 77,80 mm Durchmesser und das Teil 18.886,03 mm³ Volumen. Die Ursache ist nicht bestätigt.

Bei direktem Upload der STL-Dateien bei Unionfab ergab sich folgendes Kontrollbild.

| Wand | Fertigung für vier | Rückmeldung |
|---|---:|---|
| 0,5 mm | 57,46 $ | Unten unauffällig, oben Warnung bei 0,496 mm |
| 0,8 mm | offen | Gastkontingent ausgeschöpft |
| 1,0 mm | 115,92 $ | Beide Teile unauffällig |

Die Wandstärken und die Rundheit nach Entfernen der Stützen und Strahlen sollten vor einer Bestellung technisch bestätigt werden. Die automatischen Prüfungen liefern keine Garantie. Der Vergleich der beiden Importwege beschreibt dasselbe Bauteil, keine weiteren Bestellpositionen.

### Weitere Recherche

Die [Übersicht von DT 3D Print](https://dt3dprint.com/blog/different-metal-materials-3d-printing-price-range/) enthält allgemeine Preisangaben. Für die konkreten Hülsen wäre eine [manuelle Kalkulation](https://dt3dprint.com/order-process/) nötig. Für [IN3DTEC](https://www.in3dtec.com/request-a-quote) liegt ebenfalls kein projektbezogener Preis vor. Bei [JLC3DP](https://jlc3dp.com/help/article/aluminium6061) ist die betrachtete Aluminiumvariante 6061 wegen anderer Legierung und größerer Mindestwand ungeeignet.

Die verlinkten Webseiten dokumentieren die Verfahren und Bedingungen. Die individuellen Konfigurationen sind zeitabhängig. Nur die abgelesenen Beträge und Prüfergebnisse sind hier archiviert. Private Sitzungslinks werden nicht veröffentlicht.
