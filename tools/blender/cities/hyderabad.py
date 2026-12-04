"""Hyderabad: Charminar (1591).

Checked against a Wikipedia photo (4 Dec 2026): a square monument with a
great pointed arch on each face, four slender minarets at the corners
(~56 m) with ringed balconies and small onion domes, two storeys of
arcaded galleries and a balustrade above the arches, warm limestone/stucco;
auto-rickshaws and crowds around it. Published: 20 m square plan, arches
11 m wide, 20 m high to the arch tops. 1 unit = 1.2 m."""
import math

from cities._common import lamps, three_wheeler, wash

CITY = {
    "id": "hyderabad",
    "title": "Charminar",
    "places": ["hyderabad-in"],
    "lat": 17.3616, "lon": 78.4747, "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 1.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("charminar_stone", "#E8DCC0", 0.75)
    shade = kit.mat("charminar_shade", "#CDBF9F", 0.8)
    kit.set_walls(["#EBD9B5", "#E2C9A4", "#D8D2C2", "#F0E2C6", "#E6B98C"])
    kit.diorama(52)
    kit.box("plaza", (0, 0, 0), (40, 40, 0.07), M.plaza, base=True)
    c = kit.empty("Charminar", (0, 2.0, 0))
    W = 20 * S
    H = 20 * S
    kit.box("plinth", (0, 0, 0), (W + 2, W + 2, 0.8), shade, c, base=True)
    for k in range(4):  # four faces, each a pier frame with a great pointed arch
        rot = k * math.pi / 2
        f = kit.empty("face", (0, 0, 0.8), (0, 0, rot), c)
        span = 11 * S
        for sx in (-1, 1):
            kit.box("pier", (sx * (span / 2 + (W - span) / 4), -W / 2 + 1.0, 0), ((W - span) / 2, 2.0, H), stone, f,
                    base=True)
        kit.arch("great_arch", (0, -W / 2 + 1.0, H * 0.45), span, 1.6, 2.0, stone, f, segs=12, pointed=True)
        kit.box("spandrel", (0, -W / 2 + 1.0, H * 0.45 + span * 0.85), (span + 1.6, 2.0, H * 0.55 - span * 0.85 + 0.01),
                stone, f, base=True)
    kit.box("roof_slab", (0, 0, H + 0.8), (W, W, 0.8), shade, c, base=True)
    for lvl in range(2):  # two arcaded gallery storeys above
        z = H + 1.6 + lvl * 3.2
        w = W - 1.2 - lvl * 1.2
        kit.box("gallery", (0, 0, z), (w, w, 2.8), stone, c, base=True)
        for k in range(4):
            g = kit.empty("gallery_face", (0, 0, z), (0, 0, k * math.pi / 2), c)
            for j in range(6):
                x = -w / 2 + (j + 0.5) * w / 6
                kit.opening("gallery_arch", (x, -w / 2 + 0.15, 0.3), 1.2, 2.2, 0.3, M.window_glow, g)
        kit.box("balustrade", (0, 0, z + 2.8), (w + 0.4, w + 0.4, 0.4), shade, c, base=True)
    for sx in (-1, 1):  # minarets
        for sy in (-1, 1):
            mx, my = sx * W / 2, sy * W / 2
            kit.cyl("minaret", (mx, my, 0.8 + 21), 1.4, 42, stone, 16, c, r2=1.0)
            for z in (H * 0.55, H + 1.6, H + 8.0, H + 14.0, H + 20.0):
                kit.cyl("balcony", (mx, my, z), 1.9, 0.6, shade, 16, c)
            kit.cyl("lantern", (mx, my, 44.2), 1.0, 2.0, stone, 12, c)
            kit.onion("minaret_dome", (mx, my, 45.2), 1.2, 2.4, stone, 12, c)
    kit.building_row(-25.5, 25.8, 21.5, 7.0, (6, 10))
    for sx in (-1, 1):
        y = -16.0
        while y < 15:
            d = rnd.uniform(5, 7)
            kit.building(sx * 22.8, y + d / 2, 5.4, d - 0.5, rnd.uniform(5, 9), rooftop_tank=0.6)
            y += d
    for (x, y, yaw) in [(-10, -14, 0.2), (9, -13, 2.8), (-13, 10, 1.4), (12, 12, -1.6)]:
        three_wheeler(kit, x, y, yaw, "#E7C21A", canopy="#1E1E22")
    for k, (x, y, col) in enumerate([(-5, -12, "#D8343A"), (4, -15, "#2E62B5"), (13, -4, "#E7A321"),
                                     (-14, -2, "#1F9A6A")]):
        kit.cyl("person", (x, y, 0.8), 0.3, 1.6, kit.mat(f"cloth_{col}", col, 0.7), 8, r2=0.22)
        kit.ico("person_head", (x, y, 1.8), 0.22, kit.mat("skin", "#7A5238", 0.8))
    lamps(kit, ((-16, -16), (16, -16), (-16, 16), (16, 16)), height=4.5)
    wash(kit, (0, 2, 0), 40, 10, energy=1.1)
