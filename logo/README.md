# heimeliq-Logo

## Dateien

| Datei | Verwendung |
|---|---|
| `heimeliq-icon.svg` | Bildelement allein (Regal mit Büchern), Reetgrün auf Papier. Favicon, Avatar, App-Icon, alle quadratischen Formate. |
| `heimeliq-icon-inverse.svg` | Bildelement allein, Papier auf Reetgrün. Für dunkle Hintergründe. |
| `heimeliq-logo.svg` | Wortmarke + Bildelement, Reetgrün auf Papier. Header, Briefkopf, Print. |
| `heimeliq-logo-inverse.svg` | Wortmarke + Bildelement, Papier auf Reetgrün. Für dunkle Hintergründe. |

Erstellt und bearbeitet mit [Inkscape 1.4.3](https://inkscape.org/). Alle SVGs sind Inkscape-tauglich aufgebaut mit einem 1-Punkt-Raster bei viewBox 100×100. Die Farbe ist zentral im `<style>`-Block definiert und lässt sich an einer Stelle ändern.

## Exports

Im Unterordner [`exports/`](exports/) liegen vorgerenderte PNGs in den gängigen Einsatzgrößen — je vier Varianten pro Logotyp:

| Variante | Beschreibung |
|---|---|
| `gruen-papier` |  | Reetgrün auf Papier (Original-Hintergrund) |
| `invers` | Papier auf Reetgrün |
| `transparent` | Reetgrün-Striche auf transparentem Hintergrund |
| `invers-transparent` | Papier-Striche auf transparentem Hintergrund |

Icon-Größen: 32, 64, 128, 256, 512 px (quadratisch). Logo-Größen: 440, 880, 1760 px (Breite).

Re-Generierung der Exports per `python3 export.py` (benötigt `inkscape` und `exiftool` im `PATH`). Das Skript erzeugt die transparenten Varianten zur Laufzeit aus einer temporären SVG-Kopie ohne Hintergrund-Rechteck — die Original-SVGs bleiben unangetastet.

## Anwendung

**Strichstärke 4.5** bei viewBox 100×100, gerundete Linecaps und Joins. Diese Strichstärke sitzt im Verhältnis zur Source Serif 4 (Schnitt 500) sauber neben der Wortmarke und ist deshalb verbindlich.

**Mindestgröße** 16 px für das Bildelement, 80 px für das Logo mit Wortmarke. Darunter zerfällt die Lesbarkeit.

**Schutzraum** um das Logo: mindestens die Höhe des Buchstabens „h" in der Wortmarke nach allen Seiten freilassen.

**Hintergründe.** Reetgrün-Variante auf Papier (`#F5F1E8`) oder hellem Holz. Inverse Variante auf Reetgrün (`#3D4A3B`) oder sehr dunklen, ruhigen Hintergründen. Nicht auf gemusterte Hintergründe, nicht auf Fotos mit unruhiger Textur, nicht auf Lehm (`#B5663E`) — Lehm ist die Signalfarbe, keine Marken-Trägerfläche.

## Trademark-Hinweis

Dieses Logo ist **nicht** unter der CC-BY-SA-Lizenz des restlichen Repositories freigegeben. Nutzungsregeln stehen in [`../TRADEMARK.md`](../TRADEMARK.md).

Kurz: Du darfst das Logo unverändert verwenden, um auf heimeliq zu verweisen oder zu verlinken. Du darfst es nicht für eigene Möbel-, Werkstatt- oder Plattformprojekte nutzen, auch nicht in abgewandelter Form.
