# Pumpy-Miniatur: Druckanleitung

Miniatur des Berlin Heart EXCOR Active („Pumpy“) für eine 35-cm-Puppe.
Maßstab **1:4**, zusammengebaut ca. **82,5 × 49 × 98 mm** (B × T × H, mit Schlauchtülle).

![Vorschau](pumpy_1zu4_vorschau.png)

## Druckteile

Alle Dateien beginnen mit `pumpy_1zu4_` (z. B. `pumpy_1zu4_gehaeuse_weiss.stl`). Alle Teile liegen bereits richtig ausgerichtet auf der Druckplatte. Einfach so laden, nicht drehen. Jedes Teil wird einmal gedruckt.

| Datei | Teil | Farbe | Größe (mm) |
|---|---|---|---|
| `…gehaeuse_weiss.stl` | Gehäuse | Weiß | 82,5 × 48 × 90 |
| `…boden_blau.stl` | Bodenplatte | Dunkelblau | 73 × 40,5 × 4 |
| `…akku_links_blau.stl` | Akku links | Dunkelblau | 24 × 11 × 67,5 |
| `…akku_rechts_blau.stl` | Akku rechts | Dunkelblau | 24 × 11 × 67,5 |
| `…bedienfeld_blau.stl` | Bedienfeld mit Schlauchtülle und 2 Blindstopfen | Dunkelblau | 59 × 16,5 × 9,5 |

Alternativ: `pumpy_1zu4.stl` als einteilige Version für den Druck in einer Farbe (danach bemalen).

## Druckeinstellungen

- **Material:** PETG empfohlen (die Schlauchtülle bricht bei PLA eher ab), PLA geht auch
- **Düse:** 0,4 mm
- **Schichthöhe:** 0,12–0,16 mm (feine Details am Bedienfeld)
- **Wände:** mind. 3 Perimeter
- **Füllung:** 15–20 % (Gehäuse), 100 % (Bedienfeld, damit die Tülle stabil ist)
- **Stützmaterial:** nicht nötig
- **Akkus:** stehend drucken, wie sie geladen werden (67,5 mm hoch, schmal). Ggf. Brim verwenden, damit sie nicht umkippen.

## Zusammenbau

1. Erst **trocken einpassen**: Die Taschen im Gehäuse haben 0,15 mm Spiel pro Seite. Ist ein Teil zu stramm, die Kanten leicht abschleifen.
2. **Akkus** vorne in die beiden Vertiefungen kleben (sie sitzen 2 mm tief).
3. **Bedienfeld** oben in die Vertiefung im Deckel kleben (1,5 mm tief).
4. **Bodenplatte** flach unter das Gehäuse kleben. Sie hat keine Führung, also beim Kleben mittig ausrichten (ringsum ca. 1 mm Rand).
5. **Kleber:** Sekundenkleber (Gel) oder 2K-Epoxid.

## Schlauch

- Zwei ineinandergesteckte Silikonschläuche: **ID 4 mm / AD 6 mm** steckt in **ID 6 mm / AD 8 mm**.
- Den Schlauch auf die Schlauchtülle (Ø 3 mm, 8 mm hoch) bis ans Gehäuse aufschieben.
- Mit einem **Mini-Kabelbinder (2,5 mm breit)** in der Rille der Tülle fixieren.

## Hinweise

- Das Modell ist nach Fotos und Handmaßen erstellt, nicht originalgetreu vermessen.
- Die Teile wurden noch nicht probegedruckt. Bitte zuerst die Passung prüfen.
- Anpassungen (Maßstab, Spiel) über das Skript `pumpy.py`: `SCALE` bzw. `FIT`.
