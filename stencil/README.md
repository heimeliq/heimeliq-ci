# Sprühschablonen

Bildmarke und Wortmarke als 3D-druckbare Schablonen für den Bambu Lab A1 mini. Gesamte Sprühfläche: 30 cm breit × 40 cm hoch.

![Vorschau](vorschau.png)

| Datei | Plattenmaß | Motivmaß | Inseln / Stege |
|---|---|---|---|
| `heimeliq-schablone-icon.stl` | 160 × 160 × 1,6 mm | 120 × 120 mm | 6 / 14 |
| `heimeliq-schablone-wortmarke.stl` | 185 × 63,9 × 1,6 mm, um 45° gedreht | 165 × 43,9 mm | 3 / 6 |

Der Rand zwischen Motiv und Plattenkante ist beim Icon mindestens 20 mm breit, bei der Wortmarke mindestens 10 mm.

## Stege

Die Stege sind 1,2 mm (Icon) bzw. 0,9 mm (Wortmarke) breit und 0,6 mm hoch. Sie liegen beim Sprühen **oben**. Darunter bleibt 1,0 mm Spalt, in den die Farbe laufen kann.

## Drucken

- Die Wortmarke liegt in der STL schon um 45° gedreht. Nur so passt sie auf das Bett. In Bambu Studio nicht drehen und nicht automatisch ausrichten lassen, sondern höchstens mittig verschieben.
- Beide STL-Dateien auf je eine eigene Platte laden. **Nicht spiegeln, nicht umdrehen.** Das Motiv erscheint in Bambu Studio absichtlich spiegelverkehrt: Die Seite auf dem Druckbett ist die Sprühseite.
- Schichthöhe 0,2 mm, auch für die erste Schicht (Steg = 3 Schichten)
- Füllung 100 %
- Kein Support, kein Brim (die Wortmarke nutzt das Bett fast ganz aus)
- Material: PLA oder PETG

Die Platte nach dem Abkühlen vorsichtig vom Bett lösen. Die Inseln hängen nur an den dünnen Stegen.

## Sprühen

- Der eingravierte Pfeil zeigt nach oben und liegt auf der Sprühseite. Die Striche an den anderen Kanten markieren die Mitte.
- Dünn in mehreren Lagen sprühen, möglichst senkrecht. Für die Bereiche unter den Stegen die Dose leicht quer zum Steg nach beiden Seiten neigen.
- Der Rand ist nur 2 cm (Icon) bzw. 1 cm (Wortmarke) breit. Die Fläche rundherum mit Papier abdecken (Sprühnebel).
- Zuerst das Icon sprühen, dann die Wortmarke. Bei mindestens 1 cm Abstand liegt die zweite Platte nicht auf der ersten Farbe. In der Vorschau sind es etwa 3,3 cm. Die erste Farbe trotzdem antrocknen lassen.
- Zuerst eine Probe auf Karton sprühen.

## Neu erzeugen

`generate.py` liest die SVGs aus [`../logo/`](../logo/). Plattengröße, Dicke und Stegmaße stehen oben im Skript. Die Stegpositionen sind auf das aktuelle Logo abgestimmt. Nach Änderungen am Logo müssen sie geprüft werden.

```
pip install numpy shapely manifold3d
python3 generate.py
```

`vorschau.png` wird dabei nicht neu erzeugt.

## Rechte

Für Name und Logo gilt die [Trademark-Richtlinie](../TRADEMARK.md), auch in Form dieser Schablonen.
