# Deutscher Preisvergleich und PLA-Passversuch

## 3DZelle in Dortmund · PLA mit 1,0 mm Wandstärke

**Stand 29.12.2026** · Ein Modellpreis von 3DZelle steht aus. Die **35,86 €** für beide Mühlen sind eine Tarifschätzung einschließlich 6,99 € Hauszustellung. Es wurde nichts bestellt.

[Beide STEP-Dateien als ZIP herunterladen](https://github.com/uwarring82/bottle-grinder-sleeves/raw/refs/heads/main/quotes/PLA-1mm-STEP.zip) · [Einzeldateien und STL-Alternativen](../models/1.0mm/) · [Kontakt bei 3DZelle](https://3dzelle.de/kontakt/)

Für die Anfrage das Archiv entpacken und beide Modelle jeweils **zweimal** kalkulieren lassen. Das Archiv enthält ausschließlich die beiden unveränderten STEP-Dateien des [geprüften Modellstands](https://github.com/uwarring82/bottle-grinder-sleeves/tree/7bde6093f4f2912382c27c1715788429e0339903/models/1.0mm).

| Modell im Maßstab 1:1, Einheit mm | Anzahl | Höhe je Teil | Volumen je Teil | PLA je Teil bei 1,24 g/cm³ |
|---|---:|---:|---:|---:|
| Unterteil · [STEP](../models/1.0mm/lower-1.0mm.step) · [STL](../models/1.0mm/lower-1.0mm.stl) | 2 | 79,81 mm | 19,43868 cm³ | 24,10 g |
| Oberteil · [STEP](../models/1.0mm/upper-1.0mm.step) · [STL](../models/1.0mm/upper-1.0mm.stl) | 2 | 114,75 mm | 23,68321 cm³ | 29,37 g |
| **Satz** | **4** | | **86,24378 cm³** | **106,94 g** |

Die beiden Dateitypen sind Alternativen. Für den [Konfigurator](https://3dzelle.de/3ddruck-starten/) genügt je ein Format. Vorgesehen sind einfarbiges Standard-PLA, unveränderte Skalierung und ein gemeinsamer Versand innerhalb Deutschlands. Die CAD-Wandstärke von 1,0 mm ist unabhängig von der Schichthöhe im Druck. Die Teile sind bereits hohl. Der große Innenraum muss offen bleiben.

Für den Vergleich werden Bruttopreis, Versandkosten, mögliche Zuschläge für Stützen und technische Machbarkeit benötigt. Zu prüfen sind insbesondere die umlaufende Wand am Schulterbogen, die Rundheit des Körpers und zwei durchgehende Außenbahnen im Slicer. Eine Preisangabe allein bestätigt keine Passung.

### Ergebnis des Konfiguratorversuchs am 29.12.2026

Der Konfigurator erkannte beide STL-Dateien im Mehrfachimport. Er zeigte PLA, Weiß und 15 % Füllung als Voreinstellungen an. Die 3D-Vorschau meldete bei beiden Modellen `Error creating WebGL context`. Dasselbe trat beim Einzelimport von `lower-1.0mm.step` auf. In diesem Browser kam daher keine Preiskalkulation zustande. Das Ergebnis erlaubt keine Aussage zur Druckbarkeit. Die Dateiinhalte aller vier geprüften Exporte stimmten mit den Git-Blobs der veröffentlichten Modelle überein.

Für die Druckfreigabe bleibt insbesondere die Wandstärke offen. Der [Preishinweis von 3DZelle](https://3dzelle.de/3d-druck-preise/) nennt 1,2 mm als Beispiel für eine materialsparende Wand. Das ist keine ausdrücklich ausgewiesene Mindestwandstärke. Die angefragte Geometrie soll mit 1,0 mm geprüft werden.

## PLA nach öffentlich angegebenen Tarifen

| Wand | PLA, vier Teile | Eigendruck, nur Material | 3DZelle mit Versand | assembly-services Schumacher mit Versand |
|---|---:|---:|---:|---:|
| 0,5 mm | 53,02 g | 1,06 € | 26,99 € | 29,31 € |
| 0,8 mm | 85,27 g | 1,71 € | 30,01 € | 38,98 € |
| 1,0 mm | 106,94 g | 2,14 € | 35,86 € | 45,48 € |

Alle Werte in dieser Tabelle sind **Rechenbeispiele**. Ausgangspunkt ist die [CAD-Stückliste](../models/parts.csv). Die Spalte `mass_g_each` dort gilt für Aluminium. Für PLA wird das Volumen mit einer beispielhaften [Dichte von 1,24 g/cm³](https://www.formfutura.com/filaments/pla/transparent-pla) multipliziert. Das tatsächliche Druckgewicht hängt von Filament, Slicer, Bahnbreiten, Stützen und Haftungsrand ab. Das Ergebnis wird erst am Ende auf Cent gerundet. [Rechendaten als CSV](pla-estimates.csv)

- Eigendruck mit angenommenen 20 €/kg Filament. Strom, Arbeitszeit, Drucker und Fehldrucke sind ausgeklammert.
- [3DZelle](https://3dzelle.de/3d-druck-preise/) ab 0,27 €/g brutto, mindestens 20 € je Warenkorb, dazu [6,99 € Hermes](https://3dzelle.de/versandkosten/) für die Hauszustellung. Für den 1-mm-Satz ergeben sich 28,87 € plus 6,99 €. Der Mindestbetrag wird einmal für alle vier Teile angesetzt.
- [assembly-services Schumacher](https://www.assembly-services.de/3d-druck-preise/) ab 0,30 €/g, mindestens 15 €, dazu 6,50 € Rüsten pro Auftrag und 6,90 € Versand.

Für die erste Passprobe bietet sich 1,0 mm an. Bei 0,45 mm Extrusionsbreite und 0,2 mm Schichthöhe ergibt [Prusas Beispiel](https://help.prusa3d.com/de/article/schichten-und-konturen_1748?product=mk2-5) etwa 0,86 mm für zwei Bahnen. Die tatsächliche Bahnführung ist für das verwendete Profil zu prüfen. [PLA](https://help.prusa3d.com/de/article/pla_2062) kann bei Wärme über etwa 60 °C seine Form verlieren. Abstand zu heißen Flächen halten und nicht in die Spülmaschine geben.

## Aluminium aus Deutschland

Die folgenden Anbieter kommen für eine technische Anfrage infrage. Es liegen keine individuellen Aluminiumangebote aus Deutschland vor.

| Anbieter | Was für die Hülsen relevant ist |
|---|---|
| [Rapidobject](https://rapidobject.com/metall-3d-druck/konstruktionsrichtlinien-fuer-metall-3d-druck/) | 1,0 mm Standard, dünner bis 0,5 mm auf Kundenrisiko. [Anfrage als Privatkunde](https://rapidobject.com/3d-druck-anfrage/) möglich. |
| [CNC Speedform, Werther](https://www.cnc-ag.de/metall-sintern-slm/) | Nennt 0,3–0,4 mm kleinste Wand bei AlSi10Mg. Die Stabilität einer 115 mm hohen, offenen Hülse müsste gesondert beurteilt werden. |
| [3Faktur](https://3faktur.com/materialien/aluminium-alsi10mg/) | Empfiehlt mindestens 0,7 mm und mehr bei langen Flächen. Glasperlenstrahlen kann für die Griffigkeit interessant sein. |

[Rosswag](https://www.rosswag-engineering.de/faqs/wieviel-kosten-bauteile-aus-dem-metall-3d-druck/) nennt materialübergreifend 3–15 €/cm³. Allein der rechnerische Ansatz von 3 €/cm³ ergibt 128,28 €, 206,29 € und 258,73 € pro Satz. Das ist eine grobe Orientierung und keine verbindliche Preisuntergrenze.

[Zu den dateibasierten AlSi10Mg-Preisen aus China](README.md)
