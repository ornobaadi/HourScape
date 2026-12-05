"""Bamako: the BCEAO Tower (1990s).

Checked against Wikipedia (BCEAO Tower (Bamako); 5 Dec 2026), shapes and
colours only: Mali's tallest building, about 80 m and 20 storeys, a
square tower in the Neo-Sudanic manner of the mosques of Djenné and
Timbuktu: earth-red rendered walls, deep vertical buttress ribs, rows
of projecting wooden beams (toron), crowned by the pointed "horns"
pinnacles; on the bank of the Niger in the city centre. 1 unit = 3 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "bamako",
    "national_of": "ML",
    "title": "BCEAO Tower",
    "places": ["bamako-ml"],
    "lat": 12.6392, "lon": -8.0029, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 15),
}


def build(kit):
    M = kit.M
    earth = kit.mat("bceao_earth", "#B8674A", 0.9)
    earth2 = kit.mat("bceao_earth2", "#A65A40", 0.9)
    wood = kit.mat("toron_wood", "#6B4A2E", 0.85)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("niger", (0, 19.0, 0.05), (52, 14, 0.06), kit.mat("niger_river", "#5E8FA6", 0.12), base=True)
    kit.box("forecourt", (0, -6.0, 0), (30, 18, 0.08), M.plaza, base=True)
    tx, ty = 0.0, 2.0
    # the podium, then the tower
    kit.box("podium", (tx, ty, 0), (22, 14, 4.0), earth2, base=True)
    kit.box("tower", (tx, ty, 4.0), (10, 10, 24.0), earth, base=True)
    for i in range(-2, 3):   # buttress ribs on each face
        kit.box("rib_front", (tx + i * 2.2, ty - 5.25, 4.0), (0.8, 0.6, 25.6), earth2, base=True)
        kit.box("rib_side", (tx + 5.25, ty + i * 2.2, 4.0), (0.6, 0.8, 25.6), earth2, base=True)
        kit.cyl("horn", (tx + i * 2.2, ty - 5.25, 29.6 + 1.0), 0.5, 2.0, earth2, 6, r2=0.05)
        kit.cyl("horn_side", (tx + 5.25, ty + i * 2.2, 29.6 + 1.0), 0.5, 2.0, earth2, 6, r2=0.05)
    for z in range(6, 28, 3):   # window rows and the toron beams
        for i in range(-2, 2):
            kit.box("tower_window", (tx + i * 2.2 + 1.1, ty - 5.05, z), (1.0, 0.12, 1.6), M.window_glow, base=True)
        for i in range(-2, 3):
            kit.box("toron", (tx + i * 2.2, ty - 5.9, z + 2.0), (0.18, 0.9, 0.18), wood, base=True)
    kit.box("crown", (tx, ty, 28.0), (10.8, 10.8, 1.6), earth2, base=True)
    for i in range(-3, 4, 2):   # podium buttresses and its horns
        kit.box("podium_rib", (tx + i * 3.0, ty - 7.2, 0), (0.8, 0.6, 5.4), earth2, base=True)
        kit.cyl("podium_horn", (tx + i * 3.0, ty - 7.2, 5.4 + 0.6), 0.35, 1.2, earth2, 6, r2=0.05)
    kit.opening("podium_door", (tx, ty - 7.05, 0.2), 3.0, 3.2, 0.2, M.window_glow, pointed=False)
    wash(kit, (tx, ty, 0), 34.0, 14.0, energy=0.4)
    kit.building_row(-25, -14, 9.0, 5, (3, 6))
    kit.building_row(14, 25, 9.0, 5, (3, 6))
    for x, y in [(-20, -12), (-14, -14), (14, -14), (20, -12), (-21, 0), (21, 0)]:
        kit.tree(x, y, 0.95)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-12, -6), (12, -6)))
    traffic(kit, [(-14, 0, "#2F7A5B", "van"), (2, 1, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (15, 0, "#F2F0EA")])
