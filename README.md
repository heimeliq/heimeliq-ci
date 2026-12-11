# heimeliq-ci

<img src="logo/heimeliq-logo.svg" width="440" alt="heimeliq">

Corporate Identity von heimeliq. Schriften, Farben, Logo, Sprachregeln. Alles, was die Marke ausmacht, in einem Repository.

heimeliq ist ein Open-Source-Möbelprojekt im ländlichen Raum. Möbel werden aus regionalen Naturmaterialien gebaut, vollständig dokumentiert und unter CERN-OHL-S-2.0 als Open-Source-Hardware veröffentlicht. Dieses Repository enthält die Markenidentität: nicht die Möbel selbst, sondern die Sprache, die Bilder und die Zeichen, mit denen die Marke auftritt.

Das „iq" am Ende steht für „unique". heimeliq verkauft Möbel auf Bestellung (Auftragsfertigung) im DACH-Raum, regelbesteuert.

**Claim:** "Lass uns Dein Möbel bauen" oder "freie Möbel fürs Leben"

---

## Positionierung

Ländliche Werkstatt mit umfangreicher Dokumentation.

- 3D-Modelle
- Stücklisten
- Bauanleitungen

## Reihen

- **massiq** – Massivmöbel
- **gehriq** – Gehrungsverbindungen
- **keiliq** – French Cleat und Keilsysteme
- **workaholiq** – Betriebs- und Werkstattmöbel

Jedes Möbel oder Accessoire gehört zu genau einer Reihe. Jede Reihe bekommt auf der Website eine eigene Markenseite mit Geschichte und Konzept.

## Tonalität

Ruhig, konkret, gelegentlich warm. Zeigen statt behaupten: konkrete Materialangaben statt Adjektive. Eine Sache nach der anderen, keine geschachtelten Sätze. Wärme durch Konkretheit, nicht durch Pathos. Keine Superlative, keine Marketingsprache, keine Aktivisten-Tonlage beim Wald, keine Tech-Begeisterung.

### Drei Register

- **Dokumentation** (Repo, Stückliste, Bauanleitung): sachlich, vollständig, im Stil der Fachzeitschrift Holzwerken.
- **Werkstatt** (Website, Produktseiten): etwas wärmer, dänisch-ruhig, im Stil von Ariake/Karimoku.
- **Formaler Schriftverkehr** (Bestellung, Rechnung, AGB): sachlich-höflich.

### Ansprache

„Du" in der Werkstatt-Erzählung (Website, Produktseiten). „Sie" im automatischen E-Mail-Verkehr und in formalen Dokumenten.

## Bildwelt

Drei Räume, in denen heimeliq fotografiert wird:

- **Werkstatt** – Möbel im Bau, Werkzeug, Späne. Nicht inszeniert sauber, nicht romantisch dreckig.
- **Material** – Detailaufnahmen von Maserung, Verbindungen, Holzscharnieren. Stückliste in Bildern.
- **Wald** – dokumentarisch, eigenständig. Das Bild gehört dem Wald, nicht dem Möbel.

Tageslicht, keine Filter, keine künstliche Sättigung. Keine gestylten Wohnzimmer, keine Stockfotos, keine Models. Reale Aufstellungsorte bei Kunden (mit Einverständnis) bevorzugt. KI-Bilder nur für neutrale Kontextandeutung, nie für inszenierte Räume.

## Produktname

Jedes Produkt gehört zu einer Serie (bisher gehriq und massiq, weitere folgen) und trägt als Namen den Typ, der beschreibt, was das Produkt ist (z. B. Sideboard, Bilderrahmen, Tisch). Der Produktname lautet immer `<serie>-<typ>`, z. B. `gehriq-sideboard`.

## Dokumentation als Garantie, nicht als Produkt

Open Source bedeutet, dass jedes Möbel reparierbar und rekonstruierbar bleibt. Der Code-Teil einer Dokumentation ist dezent sichtbar (Monospace für IDs, Versionsnummern, Repo-Links), aber nicht im Logo. Sprachfiguren aus der Softwarewelt nur, wo sie inhaltlich tragen.

## Video (YouTube)

O-Ton-Hintergrundgeräusche, nachvertonte Stimme, präzise und kurz. Hände und Werkzeug im Bild, keine Person.

## Persönlichkeit

Jemand, der gerne mit Holz arbeitet, alles aufschreibt, wenig sagt — und das, was er sagt, stimmt. Erklärt, wenn gefragt. Hat Meinungen, drängt sie nicht auf.

---

## Schriften

| Schrift | Funktion | Quelle |
|---|---|---|
| Source Serif 4 | Fließtext, Überschriften, Werkstatt-Erzählung, Produkttexte. Die Marke spricht in dieser Schrift. Italic für Akzente (Region-Angaben, Zitate). Schnitte 400/500, bei großen Headlines ggf. 500/600. | [adobe-fonts/source-serif](https://github.com/adobe-fonts/source-serif/releases) |
| IBM Plex Sans | Navigation, UI-Elemente, Buttons, kleine Hilfstexte, Kategorie-Labels. Tritt dezent zurück. | [IBM/plex](https://github.com/IBM/plex/releases) |
| IBM Plex Mono | IDs (S001, E002), Versionsnummern, Dateinamen, Repo-Links, Stücklisten, Code-Blöcke. Die Code-Hälfte der Marke, sichtbar gemacht. | [IBM/plex](https://github.com/IBM/plex/releases) |

Alle drei unter SIL Open Font License (OFL) frei verwendbar. Originaldateien und Lizenzen liegen in `fonts/` (siehe Struktur unten).

---

## Farben

Erdige Palette, getragen von einer ruhigen Grundfarbe. Funktioniert neben Holzfotos, ohne sie zu zerschneiden.

| | Name | Hex | Funktion |
|---|---|---|---|
| <img src="colors/swatches/reetgruen.svg" width="48" height="48" alt="Reetgrün"> | Reetgrün | `#3D4A3B` | Grundfarbe. Trägt die Marke, primäre Buttons, Markenname im Header. |
| <img src="colors/swatches/papier.svg" width="48" height="48" alt="Papier"> | Papier | `#F5F1E8` | Warmes Off-White. Hintergrund für Werkstatt-Seiten und Dokumentation. |
| <img src="colors/swatches/tiefschwarz.svg" width="48" height="48" alt="Tiefschwarz"> | Tiefschwarz | `#1F1B17` | Sehr dunkles Braungrau, nicht reines Schwarz. Fließtext, Headlines. |
| <img src="colors/swatches/grau.svg" width="48" height="48" alt="Grau"> | Grau | `#8A857A` | Sekundärtext, Linien, Kategorie-Labels, Hilfstexte, UI-Elemente die zurücktreten. |
| <img src="colors/swatches/lehm.svg" width="48" height="48" alt="Lehm"> | Lehm | `#B5663E` | Signalfarbe, sparsam eingesetzt. Aktive Links, Repo-Verweise, Status-Marker („neu", „beta"), Hervorhebungen in der Stückliste. Nicht als Flächenfarbe, nicht in Fließtext, nicht als Schmuck. Wenn Lehm auftaucht, hat es eine Funktion. |

**Prinzip:** Reetgrün trägt, Papier rahmt, Lehm signalisiert. Die Möbelfotos selbst bringen Wärme über das Holz — die Palette tritt daneben zurück.

**Dunkelmodus:** Noch offen, aber gedanklich für Repo-orientierte Bereiche (Stücklisten-Browser, technische Dokumentation) sinnvoll, nicht für die Werkstatt-Erzählung.

---

## Logo

Wortmarke „heimeliq" in Source Serif 4 (Schnitt 500) plus Bildelement: ein quadratisches Regal mit drei stehenden Büchern; ein viertes lehnt mit der unteren rechten Ecke auf dem Regalboden und der oberen rechten Ecke an der rechten Innenwand. Die stehenden Bücher zeigen Konstruktion; das lehnende Buch zeigt, dass das Regal benutzt wird. Witz im Inhalt, nicht im Möbel.

In Reetgrün `#3D4A3B` auf Papier `#F5F1E8`, alternativ invers (Papier auf Reetgrün). Bildelement allein dient für quadratische Formate (Favicon, Avatar, App-Icon).

Quelldateien (SVG), vorgerenderte PNG-Exporte in mehreren Größen und Anwendungsregeln (Strichstärke, Mindestgröße, Schutzraum, Hintergründe) in [`logo/`](logo/) — Download direkt aus [`logo/exports/`](logo/exports/).

---

## Repository-Struktur

```
heimeliq-ci/
├── README.md                          # diese Datei
├── LICENSE                            # CC BY-SA 4.0 für Inhalte, MIT für Skripte, Ausnahmen für Logo und Schriften
├── TRADEMARK.md                       # Nutzungsrichtlinie für Name und Logo
├── logo/
│   ├── heimeliq-icon.svg              # Bildelement, Reetgrün auf Papier
│   ├── heimeliq-icon-inverse.svg      # Bildelement, Papier auf Reetgrün
│   ├── heimeliq-logo.svg              # Wortmarke + Bildelement, Reetgrün auf Papier
│   ├── heimeliq-logo-inverse.svg      # Wortmarke + Bildelement, Papier auf Reetgrün
│   ├── exports/                       # vorgerenderte PNG-Exporte (gruen-papier, invers, transparent, invers-transparent)
│   ├── export.py                      # PNG-Export-Skript (Inkscape + exiftool)
│   └── README.md                      # Anwendungshinweise, Verweis auf TRADEMARK.md
├── fonts/
│   ├── source-serif-4/
│   │   ├── *.ttf                      # Schriftdateien
│   │   ├── OFL.txt                    # SIL Open Font License
│   │   └── README.md                  # Herkunft, Version
│   ├── ibm-plex-sans/
│   │   ├── *.ttf
│   │   ├── OFL.txt
│   │   └── README.md
│   └── ibm-plex-mono/
│       ├── *.ttf
│       ├── OFL.txt
│       └── README.md
└── colors/
    ├── heimeliq-palette.txt           # Hex-Werte als Klartext, kopierfähig
    └── swatches/                      # SVG-Swatches für die README
        ├── reetgruen.svg
        ├── papier.svg
        ├── tiefschwarz.svg
        ├── grau.svg
        └── lehm.svg
```

---

## Lizenz und Markenrechte

**Inhalte** dieses Repositories (Texte, Farbpalette, Layout-Hinweise, Dokumentation) stehen unter **CC BY-SA 4.0**.

**Skripte** in diesem Repository (z.B. `logo/export.py`) stehen unter der **MIT-Lizenz** — frei verwendbar, auch in geschlossenen Projekten, solange Copyright-Hinweis und Lizenztext erhalten bleiben.

**Schriften** in `fonts/` stehen unter der **SIL Open Font License 1.1**:
- Source Serif 4 – Copyright 2014–2023 Adobe ([adobe-fonts/source-serif](https://github.com/adobe-fonts/source-serif))
- IBM Plex Sans / Mono – Copyright 2017 IBM Corp. ([IBM/plex](https://github.com/IBM/plex))

**Name „heimeliq" und Logo** sind **nicht** unter CC BY-SA freigegeben. Ihre Nutzung richtet sich nach der [Trademark-Richtlinie](TRADEMARK.md). Kurz: Verweisen ja, eigene Projekte unter dem Namen oder Logo nein.

Volltext der Bestimmungen: [`LICENSE`](LICENSE), [`TRADEMARK.md`](TRADEMARK.md).