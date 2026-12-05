"""Quito: the Basílica del Voto Nacional (consecrated 1988).

Checked against Wikipedia (Basílica del Voto Nacional; 5 Dec 2026),
shapes and colours only: the largest neo-Gothic church in the Americas,
grey stone, two tall square front towers (115 m) with pointed crowns and
a rose window between them, a long nave with pointed windows, a tall
clock tower and a green-tiled dome at the far end; the old town's
white houses with tile roofs round it and green Andean hills behind.
1 unit = 2.5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "quito",
    "national_of": "EC",
    "title": "Basílica del Voto Nacional",
    "places": ["quito-ec"],
    "lat": -0.2147, "lon": -78.5076, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("voto_stone", "#A9A49B", 0.8)
    light = kit.mat("voto_light", "#C3BEB4", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -10, 0), (20, 10, 0.08), M.plaza, base=True)
    # the hills behind
    for x, r in ((-15, 9), (2, 11), (18, 9)):
        kit.ico("pichincha", (x, 22.0, -3.0), r, kit.mat("andes_green", "#6F8F55", 0.95), squash=0.85)
    # the nave, running back from the front towers
    x0, y0 = 0.0, -4.0
    kit.box("nave", (x0, y0 + 9.0, 0), (9.0, 18.0, 10.0), stone, base=True)
    kit.prism("nave_roof", [(-4.8, 0), (4.8, 0), (0, 3.4)], 18.0, kit.mat("voto_roof", "#6E6A66", 0.7),
              loc=(x0, y0 + 18.0, 10.0), rot=(1.5708, 0, 0))
    for y in range(int(y0 + 2), int(y0 + 17), 3):
        for sx in (-1, 1):
            kit.box("nave_buttress", (x0 + sx * 4.9, y, 0), (0.8, 0.8, 8.5), light, base=True)
            kit.box("nave_window", (x0 + sx * 4.55, y + 1.5, 3.0), (0.15, 1.0, 4.0), M.window_glow, base=True)
    # the two front towers and the facade between them
    for sx in (-1, 1):
        tx = x0 + sx * 4.2
        kit.box("front_tower", (tx, y0, 0), (3.8, 3.8, 22.0), stone, base=True)
        kit.box("tower_belfry", (tx, y0, 22.0), (3.4, 3.4, 4.0), light, base=True)
        kit.opening("belfry_arch", (tx, y0 - 1.75, 22.5), 1.4, 3.0, 0.2, M.window_glow)
        kit.cyl("tower_spire", (tx, y0, 26.0 + 3.0), 2.2, 6.0, stone, 4, r2=0.0, rot=(0, 0, 0.785))
        for px in (-1.6, 1.6):
            kit.cyl("pinnacle", (tx + px, y0 - 1.6, 26.8), 0.25, 1.6, light, 4, r2=0.0)
    kit.box("facade", (x0, y0, 0), (4.6, 3.0, 14.0), stone, base=True)
    kit.cyl("rose_window", (x0, y0 - 1.55, 10.0), 1.5, 0.12, M.window_glow, 16, rot=(1.5708, 0, 0))
    kit.opening("main_door", (x0, y0 - 1.55, 0.1), 2.4, 5.0, 0.2, M.window_glow)
    kit.box("facade_gable", (x0, y0, 14.0), (3.0, 3.0, 2.4), stone, base=True)
    # the clock tower and the green dome at the back
    kit.box("rear_tower", (x0, y0 + 19.0, 0), (4.0, 4.0, 18.0), stone, base=True)
    kit.cyl("rear_clock", (x0, y0 + 16.95, 15.0), 1.1, 0.12, kit.mat("clock_face", "#F2EDE0", 0.4), 16,
            rot=(1.5708, 0, 0))
    kit.cyl("rear_spire", (x0, y0 + 19.0, 18.0 + 2.5), 2.6, 5.0, stone, 4, r2=0.0, rot=(0, 0, 0.785))
    kit.dome("crossing_dome", (x0, y0 + 13.0, 10.0), 3.4, kit.mat("voto_dome", "#4E8C6A", 0.45), h=4.0)
    wash(kit, (x0, y0, 0), 30.0, 14.0, energy=0.35)
    # the old town
    walls = ["#F2EEE4", "#EFE3C8", "#E6EEF2"]
    roof = kit.mat("clay_tile", "#B4593A", 0.75)
    for i, (x, y) in enumerate([(-20, -10), (-14, -12), (14, -12), (20, -10), (-20, 2), (20, 2), (-15, 8),
                                (15, 8)]):
        h = rnd.uniform(3.5, 6.0)
        kit.box("house", (x, y, 0), (5.0, 5.0, h), kit.mat(f"wall{i % 3}", walls[i % 3]), base=True)
        kit.box("house_roof", (x, y, h), (5.4, 5.4, 0.6), roof, base=True)
        kit.box("house_window", (x, y - 2.55, h * 0.5), (1.0, 0.12, 1.0), M.window_glow, base=True)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-6, -7), (6, -7)))
    traffic(kit, [(-14, 0, "#E8C547", "taxi", {"roof": "#E8C547"}), (2, 1, "#3A6EA5", "bus"), (15, 0, "#F2F0EA")])
