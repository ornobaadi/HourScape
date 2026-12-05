"""Kinshasa: the Limete Tower (Tour de l'Échangeur), monument to Patrice
Lumumba over the Limete interchange.

Checked against Wikipedia (Limete Tower; 5 Dec 2026), shapes and colours
only: a 210 m concrete tower, a square shaft of four tall ribs joined by
floors, slightly tapering, with a wider open crown near the top and a
mast; it stands in the middle of a big road interchange, a statue of
Lumumba at its foot. 1 unit = 5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "kinshasa",
    "national_of": "CD",
    "title": "Limete Tower",
    "places": ["kinshasa-cd"],
    "lat": -4.3586, "lon": 15.3489, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 20),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("limete_concrete", "#D8D2C6", 0.8)
    rib = kit.mat("limete_rib", "#EDE8DE", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the interchange: a ring road round a lawn, roads in on four sides
    kit.cyl("ring_road", (0, 3.0, 0.04), 15.0, 0.08, M.road, 40)
    kit.cyl("ring_lawn", (0, 3.0, 0.1), 11.0, 0.12, M.grass, 40)
    kit.box("road_back", (0, 18.0, 0.04), (6.0, 14.0, 0.08), M.road, base=True)
    kit.box("road_front", (0, -14.0, 0.04), (6.0, 6.0, 0.08), M.road, base=True)
    for sx in (-1, 1):
        kit.box("road_side", (sx * 19.5, 3.0, 0.04), (13.0, 6.0, 0.08), M.road, base=True)
    kit.box("plaza", (0, 3.0, 0.22), (10, 10, 0.12), M.plaza, base=True)

    # the tower: four ribs tapering up, floors every few units, then the crown
    x, y = 0.0, 3.0
    h = 36.0
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.beam("tower_rib", (x + sx * 2.6, y + sy * 2.6, 0.3), (x + sx * 1.7, y + sy * 1.7, h), 1.3, rib)
    for k in range(0, 9):
        z = 1.0 + k * 4.0
        w = 5.6 - 1.8 * z / h
        kit.box("tower_floor", (x, y, z), (w, w, 0.5), concrete, base=True)
    kit.box("tower_core", (x, y, 0.3), (2.4, 2.4, h), concrete, base=True)
    kit.box("crown_floor", (x, y, h), (6.4, 6.4, 0.7), concrete, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.beam("crown_rib", (x + sx * 1.7, y + sy * 1.7, h), (x + sx * 3.0, y + sy * 3.0, h + 4.0), 0.7, rib)
    kit.box("crown_top", (x, y, h + 4.0), (6.4, 6.4, 0.8), concrete, base=True)
    kit.box("crown_glass", (x, y, h + 0.7), (4.4, 4.4, 3.3), M.window_glow, base=True)
    kit.cyl("mast", (x, y, h + 4.8 + 3.0), 0.25, 6.0, M.steel, 8, r2=0.08)
    kit.ico("mast_light", (x, y, h + 10.9), 0.3, M.bulb)
    # Lumumba's statue at the foot, arm raised
    bronze = kit.mat("lumumba_bronze", "#4E3B2A", 0.4)
    kit.box("statue_plinth", (x, y - 6.5, 0.34), (1.8, 1.8, 1.6), M.stone, base=True)
    kit.cyl("statue_body", (x, y - 6.5, 2.9), 0.45, 2.0, bronze, 8, r2=0.35)
    kit.ico("statue_head", (x, y - 6.5, 4.2), 0.32, bronze)
    kit.beam("statue_arm", (x + 0.3, y - 6.5, 3.6), (x + 0.6, y - 6.5, 5.0), 0.22, bronze)
    wash(kit, (x, y, 0.3), 40.0, 7.0, energy=0.35)

    # the city round the interchange
    kit.building_row(-24, -12, 14.0, 7, (5, 10))
    kit.building_row(12, 24, 14.0, 7, (5, 10))
    kit.building_row(-24, -14, -9.0, 6, (3, 6))
    kit.building_row(14, 24, -9.0, 6, (3, 6))
    for px, py in [(-9, -3), (9, -3), (-9, 9), (9, 9), (-6, 13), (6, 13)]:
        kit.palm(px, py, 0.75)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-13, -3), (13, -3)))
    traffic(kit, [(-14, 0, "#E9C53A", "taxi", {"roof": "#E9C53A"}), (2, 1, "#E9C53A", "van"),
                  (15, 0, "#3A6EA5", "bus")])
