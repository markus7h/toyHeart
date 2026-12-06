# toyHeart

Miniatur Heart-Pump System for Toys

<img src="baby%20born%20mit%20pumpy.jpeg" alt="Puppe mit gedrucktem Pumpy / Doll with printed Pumpy" width="360">

*Gedruckter Pumpy an einer Puppe, per Silikonschlauch mit einer Blutpumpe verbunden.*  
*Printed Pumpy on a doll, connected to a blood pump by silicone tubing.*

![Vorschau / Preview](pumpy_1zu4_vorschau.png)

**[Deutsch](#deutsch) · [English](#english)**

---

## Deutsch

### Worum geht es?

Kinder, die auf ein Spenderherz warten, sind oft monatelang an ein Herzunterstützungssystem angeschlossen, etwa an den Antrieb **Berlin Heart EXCOR Active** („Pumpy“). Dieses Projekt ist eine **3D-druckbare Miniatur von Pumpy im Maßstab 1:4** für eine 35-cm-Puppe. So bekommt auch das Kuscheltier oder die Puppe „ihr eigenes Herz“. Das kann Kindern helfen, ihre Situation spielerisch zu verstehen.

Zusammengebaut ist die Miniatur ca. **82,5 × 49 × 98 mm** groß (B × T × H, mit Schlauchtülle).

### Inhalt des Repos

| Datei | Beschreibung |
|---|---|
| `pumpy_1zu4_*.stl` | Einzelteile für den mehrfarbigen Druck (Gehäuse weiß, Rest dunkelblau) |
| `pumpy_1zu4.stl` | Einteilige Version zum Druck in einer Farbe (danach bemalen) |
| `pumpy_1zu4_farben.3mf` | Fertiges Projekt mit allen Teilen und Farben |
| `pumpy.py` | Python-Skript, das alle Modelle erzeugt (trimesh + manifold3d) |
| `Pumpy_Massblatt_V2.pdf` | Maßblatt des Originalgeräts, Grundlage für das Modell |
| `Pumpy_Druckanleitung.md` / `.pdf` | Druckeinstellungen und Zusammenbau |

### Schnellstart

1. Die STL-Dateien oder die `.3mf` in den Slicer laden. Die Teile liegen schon richtig ausgerichtet, also nicht drehen.
2. PETG (oder PLA), Düse 0,4 mm, Schichthöhe 0,12–0,16 mm, kein Stützmaterial.
3. Die Teile verkleben und den Schlauch auf die Tülle schieben. Verwendet werden zwei ineinandergesteckte Silikonschläuche: ID 4 / AD 6 mm in ID 6 / AD 8 mm.

Alle Details stehen in der [Druckanleitung](Pumpy_Druckanleitung.md).

### Modell anpassen

```bash
pip install numpy trimesh manifold3d
python pumpy.py
```

Im Skript lassen sich `SCALE` (Maßstab, Standard 1/4) und `FIT` (Spiel der Steckverbindungen) ändern.

### Verwendete Teile

- Puppe: [BABY born Anna Rose 36 cm Stoffpuppe](https://www.amazon.de/dp/B0DW9GTGJ6)
- Silikonschlauch außen, ID 6 mm / AD 8 mm: [Amazon](https://www.amazon.de/dp/B0CYGQD96H)
- Silikonschlauch innen, ID 4 mm / AD 6 mm: [Amazon](https://www.amazon.de/dp/B0DPQ87XFK)

### Siehe auch

- Ein weiteres Modell der Berlin-Heart-Pumpe auf Printables: [Model Berlin Heart Pump](https://www.printables.com/model/285075-model-berlin-heart-pump)

### Hinweise

- Das Modell wurde nach Fotos und Handmaßen erstellt und ist nicht originalgetreu vermessen.
- Die Teile sind noch nicht probegedruckt. Bitte zuerst die Passung prüfen.
- Das ist ein Spielzeug bzw. Anschauungsmodell, **kein Medizinprodukt**. Für kleine Kinder können Kleinteile ein Verschluckungsrisiko sein.
- „Berlin Heart“, „EXCOR“ und „BABY born“ sind Marken ihrer jeweiligen Inhaber. Dieses Projekt steht in keiner Verbindung zu den Herstellern.

---

## English

### What is this?

Children waiting for a donor heart are often connected to a ventricular assist device for months, for example the **Berlin Heart EXCOR Active** driver (nicknamed “Pumpy”). This project is a **3D-printable 1:4 scale miniature of Pumpy** for a 35 cm doll, so the child's doll or plush toy can have “its own heart” too. This can help children understand their situation through play.

The assembled miniature measures about **82.5 × 49 × 98 mm** (W × D × H, including the hose nozzle).

### Repository contents

| File | Description |
|---|---|
| `pumpy_1zu4_*.stl` | Individual parts for multi-color printing (housing white, everything else dark blue) |
| `pumpy_1zu4.stl` | Single-piece version for printing in one color (paint afterwards) |
| `pumpy_1zu4_farben.3mf` | Ready-made project with all parts and colors |
| `pumpy.py` | Python script that generates all models (trimesh + manifold3d) |
| `Pumpy_Massblatt_V2.pdf` | Dimension sheet of the original device that the model is based on (German) |
| `Pumpy_Druckanleitung.md` / `.pdf` | Print settings and assembly instructions (German) |

(`1zu4` = 1:4, `gehaeuse` = housing, `boden` = base plate, `akku_links/rechts` = battery left/right, `bedienfeld` = control panel, `weiss`/`blau` = white/blue.)

### Quick start

1. Load the STL files or the `.3mf` into your slicer. The parts are already oriented correctly, so don't rotate them.
2. PETG (or PLA), 0.4 mm nozzle, 0.12–0.16 mm layer height, no supports.
3. Glue the parts together and push the tubing onto the nozzle. Two nested silicone tubes are used: ID 4 / OD 6 mm inside ID 6 / OD 8 mm.

For details, see the [printing guide](Pumpy_Druckanleitung.md) (German).

### Customizing the model

```bash
pip install numpy trimesh manifold3d
python pumpy.py
```

In the script you can change `SCALE` (default 1/4) and `FIT` (clearance of the press-fit parts).

### Parts used

- Doll: [BABY born Anna Rose 36 cm soft doll](https://www.amazon.de/dp/B0DW9GTGJ6)
- Outer silicone tube, ID 6 mm / OD 8 mm: [Amazon](https://www.amazon.de/dp/B0CYGQD96H)
- Inner silicone tube, ID 4 mm / OD 6 mm: [Amazon](https://www.amazon.de/dp/B0DPQ87XFK)

### See also

- Another model of the Berlin Heart pump on Printables: [Model Berlin Heart Pump](https://www.printables.com/model/285075-model-berlin-heart-pump)

### Notes

- The model is based on photos and hand measurements, not on precise measurements of the original.
- The parts have not been test-printed yet. Please check the fit first.
- This is a toy / display model, **not a medical device**. Small parts may be a choking hazard for young children.
- “Berlin Heart”, “EXCOR” and “BABY born” are trademarks of their respective owners. This project is not affiliated with the manufacturers.
