"""Bogotá: Monserrate over La Candelaria.

Checked against Wikipedia (Monserrate; La Candelaria; 5 Dec 2026), shapes
and colours only: a steep mountain clothed in green forest, 3,152 m,
straight above the old town; on its summit the white sanctuary of the
Fallen Lord (17th century, rebuilt), a church with two short towers; a
cable car climbs the face; at the foot, colonial houses with white walls,
coloured doors and clay-tile roofs. Mountain compressed for the tile."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "bogota",
    "national_of": "CO",
    "title": "Monserrate",
    "places": ["bogota-co"],
    "lat": 4.6058, "lon": -74.0557, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    forest = kit.mat("monserrate_forest", "#4C7A45", 0.95)
    forest2 = kit.mat("monserrate_forest2", "#5E8C4F", 0.95)
    white = kit.mat("sanctuary_white", "#F4F1EA", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the mountain: stacked, squashed masses rising to the summit
    for x, y, z, r, sq, mat in [(0, 12, -6, 20, 0.95, forest), (-6, 9, 4, 12, 0.9, forest2),
                                (4, 10, 8, 11, 0.95, forest), (1, 11, 16, 8.0, 0.8, forest2)]:
        kit.ico("mountain", (x, y, z), r, mat, squash=sq)
    kit.box("summit", (1.0, 11.0, 21.6), (9.0, 6.0, 1.0), M.stone, base=True)
    # the sanctuary
    sx, sy, sz = 1.0, 11.0, 22.6
    kit.box("church_nave", (sx, sy + 0.6, sz), (4.0, 5.0, 3.0), white, base=True)
    kit.box("church_roof", (sx, sy + 0.6, sz + 3.0), (4.2, 5.2, 0.5), kit.mat("church_roof", "#A1553A", 0.7), base=True)
    for tx in (-1.4, 1.4):
        kit.box("church_tower", (sx + tx, sy - 1.9, sz), (1.3, 1.3, 5.0), white, base=True)
        kit.cyl("tower_cap", (sx + tx, sy - 1.9, sz + 5.5), 0.8, 1.0, white, 4, r2=0.0)
    wash(kit, (sx, sy, sz), 8.0, 8.0, energy=0.5)
    kit.opening("church_door", (sx, sy - 1.95, sz + 0.2), 1.0, 1.8, 0.2, M.window_glow)
    # the cable car line down the face
    kit.beam("cable", (sx + 3.5, sy - 3.0, sz + 0.8), (10.0, -4.0, 3.0), 0.08, M.pole)
    kit.box("cable_car", (7.2, 0.5, 9.0), (1.2, 0.9, 1.0), kit.mat("cable_car", "#C8302B", 0.5), base=True)
    kit.box("cable_station", (10.0, -4.5, 0), (4.0, 3.0, 3.0), white, base=True)
    # La Candelaria: colonial houses along the foot
    walls = ["#F2EEE4", "#EFE3C8", "#E9D9BB", "#F4F1EA"]
    doors = ["#2F6E8E", "#B1442F", "#3C7A4A", "#C79A2E"]
    roof = kit.mat("clay_tile", "#B4593A", 0.75)
    for i, x in enumerate(range(-24, 25, 5)):
        if 7 <= x <= 13:
            continue
        y, h = -9.0 + rnd.uniform(-1, 1), rnd.uniform(3.5, 5.5)
        kit.box("house", (x, y, 0), (4.6, 5.0, h), kit.mat(f"wall{i % 4}", walls[i % 4]), base=True)
        kit.box("house_roof", (x, y, h), (5.0, 5.6, 0.6), roof, base=True)
        kit.box("house_door", (x, y - 2.55, 0.1), (1.0, 0.15, 2.0), kit.mat(f"door{i % 4}", doors[i % 4]),
                base=True)
        kit.box("house_window", (x + 1.4, y - 2.55, 2.4), (0.8, 0.12, 0.9), M.window_glow, base=True)
    for x in (-22, -12, -2, 18):
        kit.tree(x, -15.5, 0.8)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-18, -16.5), (18, -16.5)))
    traffic(kit, [(-14, 0, "#E9C53A", "taxi", {"roof": "#E9C53A"}), (2, 1, "#C8302B", "bus"), (15, 0, "#F2F0EA")])
