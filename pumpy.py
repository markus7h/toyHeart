"""Pumpy (Berlin Heart EXCOR Active) als Puppen-Miniatur.

Modelliert in Original-Millimetern nach Pumpy_Massblatt_V2.pdf, skaliert mit SCALE.
X = Breite, Y = Tiefe (Front = -Y), Z = Höhe.
"""
import sys
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection

SCALE = 1 / 4
SEG = 96  # Kurvenauflösung
OUT = "pumpy_1zu4"


# ---------- Grundriss ----------
def outline(a, b, n=2.6):
    """Superellipse mit Halbachsen a (x) und b (y), Front (-y) etwas bauchiger."""
    t = np.linspace(0, 2 * np.pi, SEG, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    x = a * np.sign(c) * np.abs(c) ** (2 / n)
    y = b * np.sign(s) * np.abs(s) ** (2 / n)
    y = np.where(y < 0, y * 1.06, y * 0.94)  # Front gewölbt, Rücken flacher
    return CrossSection([np.column_stack([x, y]).tolist()])


def body_half(z):
    """Halbachsen des Rumpfs auf Höhe z (verjüngt nach unten)."""
    t = (z - 15) / (300 - 15)
    return 150 + 10 * t, 85 + 5 * t


def prism(z0, z1, grow=0.0):
    a0, b0 = body_half(z0)
    a1, b1 = body_half(z1)
    a0, b0, a1, b1 = a0 + grow, b0 + grow, a1 + grow, b1 + grow
    m = outline(a0, b0).extrude(z1 - z0, scale_top=(a1 / a0, b1 / b0))
    return m.translate((0, 0, z0))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def slab(a, b, z, h=0.01):
    return outline(a, b).extrude(h).translate((0, 0, z))


def rounded_box(x0, x1, y0, y1, z0, z1, r):
    cs = CrossSection.square((x1 - x0 - 2 * r, y1 - y0 - 2 * r)).offset(r, circular_segments=SEG // 2)
    return cs.extrude(z1 - z0).translate((x0 + r, y0 + r, z0))


def cyl(x, y, z0, h, d):
    return Manifold.cylinder(h, d / 2, d / 2, SEG // 2).translate((x, y, z0))


def union(parts):
    out = parts[0]
    for p in parts[1:]:
        out = out + p
    return out


# ---------- Teile ----------
LID_Z0, LID_TOP = 300, 360
P = 1 / SCALE  # Druck-mm -> Original-mm
FIT = 0.15 * P  # Spiel pro Seite zwischen Steckteil und Tasche (Druck-mm)

base = prism(0, 16, grow=-4)                     # dunkelblaue Bodenplatte (flach verklebt)
body = prism(16, LID_Z0 + 1)
lid = Manifold.batch_hull([
    slab(160, 92, LID_Z0),
    slab(165, 100, LID_Z0 + 8),
    slab(165, 100, LID_TOP - 12),
    slab(157, 93, LID_TOP - 2),
    slab(148, 84, LID_TOP - 0.01),
])

# Frontaussparung im Deckel, damit die Akku-Oberseiten sichtbar sind
lid = lid - box(-121, 121, -200, -70, LID_Z0 - 1, 500)

# Tragegriff (Bügel vorne) + Griffmulde dahinter
handle = Manifold.batch_hull([
    Manifold.sphere(10, 32).translate((x, y, 367))
    for x in (-100, 100) for y in (-62, -50)
] + [cyl(x, y, LID_TOP - 20, 1, 20) for x in (-102, 102) for y in (-62, -50)])
grip_hole = rounded_box(-85, 85, -38, -12, LID_TOP - 25, 500, 10)

# Akkus vorne: gewölbte Schalen (5 mm vor, 8 mm in einer Tasche im Gehäuse)
front = box(-500, 500, -500, 0, 0, 500)


def battery(x0, x1, c=0.0):
    """c > 0 liefert die etwas größere Tasche im Gehäuse."""
    return ((prism(60 - c, 330 + c, grow=5 + c) - prism(0, 400, grow=-8 - c))
            ^ front ^ box(x0 - c, x1 + c, -500, 500, 0, 500))


BAT_X = ((-118, -22), (22, 118))
batteries = []
for x0, x1 in BAT_X:
    # Griffmulde oben im Akku
    bat = battery(x0, x1) - (box(x0 + 10, x1 - 10, -500, 500, 238, 285) - prism(0, 400, grow=2))
    batteries.append(bat)
center_fill = prism(LID_Z0, 322) ^ box(-121, 121, -500, 0, 0, 500)  # Boden der Deckel-Aussparung

# Verriegelung am Mittelsteg
latch = (prism(90, 215, grow=3) ^ front ^ box(-15, 15, -500, 500, 0, 500))
latch = latch + (prism(95, 110, grow=7) ^ front ^ box(-8, 8, -500, 500, 0, 500))

# Bedienfeld oben (dunkelblau) mit Displays und Anschlüssen
panel = rounded_box(-125, 110, 12, 78, LID_TOP - 6, LID_TOP + 3, 18)
panel_pocket = rounded_box(-125 - FIT, 110 + FIT, 12 - FIT, 78 + FIT, LID_TOP - 6 - FIT, LID_TOP + 10, 18 + FIT)
displays = (rounded_box(45, 105, 20, 70, LID_TOP + 1.5, 500, 4)
            + rounded_box(-120, -78, 28, 62, LID_TOP + 1.5, 500, 4))
panel = panel - displays

# Roter Anschluss: Steckbuchse ohne Tülle für ineinandergesteckte Silikonschläuche
# 6/8 mm (außen) und 4/6 mm (innen). Der 8-mm-Schlauch wird stramm in die Bohrung
# gesteckt; sie geht durch Kragen und Bedienfeld bis ins Gehäuse (Druck-mm).
TUBE_OD = 8.0      # Außendurchmesser des äußeren Schlauchs
SOCKET_DEPTH = 10  # Einstecktiefe ab Kragenoberkante
COLLAR_D, COLLAR_H = 11, 2
z = LID_TOP
SOCKET_XY = (-52, 45)
collar = cyl(*SOCKET_XY, z - 1, COLLAR_H * P + 1, COLLAR_D * P)
socket_top = z + COLLAR_H * P
socket = cyl(*SOCKET_XY, socket_top - SOCKET_DEPTH * P, SOCKET_DEPTH * P + 1, TUBE_OD * P)
connectors = collar


def capped_port(x, y):
    """Anschluss mit Blindstopfen: Flansch, Hals, Kappe mit Fase und Trennfuge."""
    z = LID_TOP
    flange = cyl(x, y, z, 1.2 * P, 7.5 * P)
    neck = cyl(x, y, z, 3 * P, 5 * P)
    cap = cyl(x, y, z + 2.3 * P, 2.2 * P, 6.5 * P)
    top = Manifold.cylinder(0.8 * P, 3.25 * P, 2.5 * P, SEG // 2).translate((x, y, z + 4.5 * P))
    seam = cyl(x, y, z + 2.3 * P, 0.3 * P, 7 * P) - cyl(x, y, z + 2.3 * P, 0.3 * P, 6 * P)
    return flange + neck + cap + top - seam


connectors = connectors + capped_port(5, 55) + capped_port(28, 30)

# Rückseite: Y-förmige Mulde mit Typenschild + Lüftungsgitter
back = box(-500, 500, 0, 500, 0, 500)
shell = prism(0, 400, grow=20) - prism(0, 400, grow=-4)
yshape = CrossSection([[(-75, 296), (-30, 215), (-65, 200), (-65, 60),
                        (65, 60), (65, 200), (30, 215), (75, 296)]])
yshape = yshape.extrude(400).rotate((90, 0, 0)).translate((0, 400, 0))
back_recess = shell ^ back ^ yshape
plate = (prism(90, 175, grow=-2) ^ back ^ box(-55, 55, -500, 500, 0, 500))
vents = []
for xs in (np.arange(-135, -95, 8), np.arange(99, 139, 8)):
    for x in xs:
        for z in np.arange(205, 262, 8):
            vents.append(Manifold.cylinder(60, 2.2, 2.2, 12).rotate((-90, 0, 0)).translate((x, 70, z)))
vents = union(vents) - prism(0, 400, grow=-4)

white_solid = union([body, lid, handle, center_fill, latch]) - grip_hole - back_recess - vents
white_solid = white_solid + plate
navy_parts = {
    "boden_blau": base,
    "akku_links_blau": batteries[0],
    "akku_rechts_blau": batteries[1],
    "bedienfeld_blau": panel + connectors - socket,
}
# Taschen mit Spiel, damit die blauen Teile nach dem Druck hineinpassen
pockets = union([battery(x0, x1, FIT) for x0, x1 in BAT_X] + [panel_pocket, base])
white = white_solid - pockets - socket
white = union([c for c in white.decompose() if c.volume() > 1])  # Splitter aus Booleschen Ops entfernen
navy = union(list(navy_parts.values()))


# ---------- Export ----------
def to_mesh(m):
    m = m.scale((SCALE, SCALE, SCALE))
    mesh = m.to_mesh()
    return trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts, process=False)


def export_on_plate(mesh, name):
    """Einzelteil auf die Druckplatte legen (z=0, mittig) und speichern."""
    m = mesh.copy()
    lo, hi = m.bounds
    m.apply_translation([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
    m.export(f"{OUT}_{name}.stl")
    assert m.is_watertight, name
    print(f"  {name}: {np.round(m.extents, 1)} mm")


full = to_mesh(white_solid + navy - socket)  # einteilige Version ohne Fugen
w, n = to_mesh(white), to_mesh(navy)
full.export(f"{OUT}.stl")
print("Einzelteile:")
export_on_plate(w, "gehaeuse_weiss")
for name, part in navy_parts.items():
    export_on_plate(to_mesh(part), name)
scene = trimesh.Scene()
w.visual.face_colors = [235, 235, 228, 255]
n.visual.face_colors = [30, 40, 95, 255]
scene.add_geometry(w, node_name="Gehaeuse_weiss")
scene.add_geometry(n, node_name="Akkus_Boden_Panel_blau")
scene.export(f"{OUT}_farben.3mf")

print("watertight:", full.is_watertight, w.is_watertight, n.is_watertight)
print("Maße (mm):", np.round(full.extents, 1), " Volumen cm³:", round(full.volume / 1000, 1))

if "--render" in sys.argv:
    # Raycast-Vorschau (matplotlib sortiert 3D-Flächen nicht sauber)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    both = trimesh.util.concatenate([w, n])
    is_navy = np.r_[np.zeros(len(w.faces), bool), np.ones(len(n.faces), bool)]
    lo, hi = both.bounds
    c = (lo + hi) / 2
    R = np.linalg.norm(hi - lo) / 2
    views = [("Front", -90, 5), ("Seite", 0, 5), ("Rücken schräg", 120, 25), ("Oben schräg", -70, 55)]
    fig, axes = plt.subplots(1, 4, figsize=(16, 5))
    px = 320
    for ax, (name, az, el) in zip(axes, views):
        a, e = np.radians(az), np.radians(el)
        d = -np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])  # Blickrichtung
        right = np.cross(d, [0, 0, 1]); right /= np.linalg.norm(right)
        up = np.cross(right, d)
        u, v = np.meshgrid(np.linspace(-R, R, px), np.linspace(R, -R, px))
        origins = c - d * 3 * R + u[..., None] * right + v[..., None] * up
        dirs = np.broadcast_to(d, origins.shape)
        tri, ray = both.ray.intersects_id(origins.reshape(-1, 3), dirs.reshape(-1, 3), multiple_hits=False)
        img = np.ones((px * px, 3))
        light = -d + up * 0.6 + right * 0.3; light /= np.linalg.norm(light)
        shade = 0.35 + 0.65 * np.clip(both.face_normals[tri] @ light, 0, 1)
        col = np.where(is_navy[tri, None], [0.17, 0.22, 0.5], [0.95, 0.95, 0.92])
        img[ray] = shade[:, None] * col
        ax.imshow(img.reshape(px, px, 3)); ax.set_title(name); ax.axis("off")
    plt.tight_layout()
    plt.savefig(f"{OUT}_vorschau.png", dpi=100)
