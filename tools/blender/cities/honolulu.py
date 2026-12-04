"""Honolulu: Diamond Head crater rising behind Waikiki beach, hotel towers,
palms, outrigger canoes and surfboards.

Proportions (from memory of published figures, not verified this session): tuff cone ~232 m high, ~1 km
across, its sharp south-west rim (Lēʻahi) facing the sea; Waikiki's sand
beach and the hotel strip along Kalākaua Ave in front of it.
Stylised to fit the tile."""
import math

CITY = {
    "id": "honolulu",
    "title": "Diamond Head and Waikiki",
    "places": ["honolulu-us"],
    "lat": 21.2620,
    "lon": -157.8058,
    "tz_hours": -10,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    tuff = kit.mat("tuff", "#A08A62", 0.95)
    tuff_green = kit.mat("tuff_green", "#7F8E55", 0.95)
    sand = kit.mat("waikiki_sand", "#EEDDB4")
    kit.set_walls(["#F1EADB", "#E8D7B8", "#D9E3E8", "#F4E6D0", "#E5E1D6"])

    kit.diorama(52)
    kit.water(0, -18.5, 52, 15)
    kit.box("beach", (0, -9.0, 0), (52, 5.0, 0.12), sand, base=True)
    kit.box("ground", (0, 9.0, 0), (52, 31, 0.06), M.plaza, base=True)

    # Diamond Head: a ring-shaped cone with a high sharp rim on the seaward side
    cx, cy = 9.5, 12.5
    outer = [(15, 0), (12.5, 4), (10, 8.5), (8.8, 10.5), (7.9, 11), (7.1, 9.5), (5.8, 7.0), (0, 6.5)]
    kit.lathe("diamond_head", outer, tuff_green, 24, (cx, cy, 0), sx=1.1, sy=0.8)
    # Lēʻahi peak: a sharp ridge on the south-west side of the rim
    kit.prism("leahi", [(cx - 14, cy - 8), (cx - 6, cy - 9), (cx - 4, cy - 3), (cx - 12, cy - 1)], 15.5, tuff,
              top_scale=0.12)
    for k in range(10):  # erosion gullies on the flanks
        a = math.radians(200 + k * 14)
        kit.beam("gully", (cx + math.cos(a) * 15 * 1.1, cy + math.sin(a) * 15 * 0.8, 0.2),
                 (cx + math.cos(a) * 8.5 * 1.1, cy + math.sin(a) * 8.5 * 0.8, 10.0), 0.6, tuff)

    # Waikiki hotel strip on the left, low-rise behind the beach
    for x, yy, w, h in [(-21.5, -1, 5.5, 22), (-15, -1, 5.0, 26), (-21.5, 8, 5.5, 18), (-15, 8.5, 5, 15),
                        (-8.5, -0.5, 4.5, 12), (-21, 17, 6, 12)]:
        kit.building(x, yy, w, w * 1.2, h, rooftop_tank=0, stair_room=0.2)
        for z in range(3, int(h) - 1, 3):
            kit.box("balconies", (x, yy - w * 0.6 - 0.25, z), (w - 0.4, 0.5, 0.15), M.marble, base=True)
    for x in range(-24, 25, 3):
        kit.palm(x + rnd.uniform(-0.5, 0.5), -5.8 + rnd.uniform(-0.6, 0.6), rnd.uniform(0.95, 1.25))
    # outrigger canoes and surfboards
    for x, yy in [(-10, -14), (4, -17)]:
        canoe(kit, x, yy)
    board_cols = ["#F2C230", "#2E62B5", "#C83A32", "#2F8C5A", "#F4F1EA"]
    for k in range(6):
        kit.box("surfboard", (-4 + k * 1.1, -9.8, 0.12), (0.5, 2.2, 0.08), kit.mat(f"board{k % 5}", board_cols[k % 5], 0.4),
                base=True, rot=(0, 0, 0.2))
    for k in range(5):  # beach umbrellas
        ux = 8 + k * 3.2
        kit.cyl("umbrella_pole", (ux, -9.5, 1.1), 0.05, 2.0, M.iron, 6)
        kit.cyl("umbrella", (ux, -9.5, 2.2), 1.1, 0.5, kit.mat(f"umb{k % 5}", board_cols[k % 5], 0.6), 8, r2=0.1)
    for p in [(-12, -6.5), (0, -6.5), (12, -6.5), (22, -6.5)]:
        kit.lamp(*p, height=4.0)
    kit.floodlight((-12, -12, 0.5), (-18, 3, 14), energy=9000, cone_deg=50)
    kit.vehicle(2, 1.5, 0, "#E8E4DA", "car")
    kit.vehicle(-4, 3.5, math.pi, "#2F6FC8", "bus")


def canoe(kit, x, y):
    e = kit.empty("outrigger", (x, y, 0.02), (0, 0, 0.1))
    wood = kit.mat("koa", "#8A5A3C", 0.7)
    kit.prism("hull", [(-3.5, -0.4), (3.0, -0.4), (3.8, 0), (3.0, 0.4), (-3.5, 0.4)], 0.6, wood, parent=e)
    kit.box("ama", (0, 2.2, 0), (4.0, 0.3, 0.3), wood, e, base=True)
    for ix in (-1.2, 1.2):
        kit.beam("iako", (x + ix, y, 0.6), (x + ix, y + 2.2, 0.35), 0.1, wood)
