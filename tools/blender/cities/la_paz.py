"""Bolivia: La Paz under Illimani.

Drawn from the user's reference photo and general knowledge, shapes and
colours only: the city poured into its canyon, a few towers in the centre
and then thousands of small brick-red and plastered houses climbing the
steep brown slopes in tiers; the red and yellow cabins of Mi Teleferico
crossing over the roofs; and behind it all the triple snow peaks of
Illimani. At night the slopes are a sea of warm lights.
Heights compressed; 1 unit = 4 m."""
import math

from cities._common import traffic

CITY = {
    "id": "la_paz",
    "national_of": "BO",
    "title": "La Paz and Illimani",
    "places": ["la-paz-bo"],
    "lat": -16.4958, "lon": -68.1333, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (0.0, 4, 12),
}

# terraces climbing to the back: (y0, y1, height)
TIERS = ((-6.0, 1.0, 2.5), (1.0, 7.5, 5.0), (7.5, 13.5, 7.5), (13.5, 19.0, 10.0))


def snow_peak(kit, cx, w, d, h, rock, snow, y0=18.5, ts=0.12, t0=0.55):
    """A ridge prism of rock with a snow cap following the same slopes."""
    x0, x1 = cx - w / 2, cx + w / 2
    kit.prism("illimani_rock", [(x0, y0), (x1, y0), (x1, y0 + d), (x0, y0 + d)], h, rock, top_scale=ts)
    s0 = (1 - t0 * (1 - ts)) * 1.03
    hw, hd = w / 2 * s0, d / 2 * s0
    yc = y0 + d / 2
    kit.prism("illimani_snow", [(cx - hw, yc - hd), (cx + hw, yc - hd), (cx + hw, yc + hd), (cx - hw, yc + hd)],
              h * (1 - t0) + 0.15, snow, z=h * t0 - 0.05, top_scale=ts / s0)


def house(kit, x, y, z, w, d, h):
    m = kit.rnd.choice(kit.M.buildings)
    kit.box("house", (x, y, z), (w, d, h), m, base=True)
    if kit.rnd.random() < 0.35:   # unfinished brick top storey with rebar stubs
        kit.box("top_room", (x - w / 4, y + d / 4, z + h), (w / 2, d / 2, 1.2), m, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    earth = kit.mat("altiplano_earth", "#9A7B5C", 0.95)
    rock = kit.mat("illimani_rock", "#6F6A70", 0.95)
    snow = kit.mat("illimani_snow", "#E9EEF3", 0.6)
    red = kit.mat("teleferico_red", "#C8322E", 0.5)
    kit.set_walls(["#B9603F", "#C9774F", "#A85A3E", "#D79B73", "#E3D2BC", "#C98F6A", "#B4704C"])
    kit.diorama(52)
    kit.box("valley_floor", (0, -12.5, 0), (52, 13.0, 0.05), kit.mat("valley_floor", "#B7A58C", 0.95), base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # the centre: a few towers and dense blocks on the valley floor
    for (x, y, w, d, h) in ((20.0, -13.0, 5, 5, 6.0), (-8.0, -10.0, 5, 5, 13.0), (0.0, -11.0, 6, 5, 9.0),
                            (9.0, -9.5, 5, 5, 15.0), (-14.0, -9.0, 5, 5, 8.0), (14.5, -8.0, 4, 3.5, 10.0)):
        kit.building(x, y, w, d, h, rooftop_tank=0.5, stair_room=0.3)

    # the tiers of the hillside, each packed with small houses
    for (y0, y1, z) in TIERS:
        kit.box("slope", (0, (y0 + y1) / 2, 0), (52, y1 - y0, z), earth, base=True)
        for row in (y0 + 1.4, y1 - 1.4):
            x = -24.5
            while x < 24.0:
                w = rnd.uniform(2.6, 4.2)
                house(kit, x + w / 2, row, z, w - 0.5, 2.2, rnd.uniform(2.0, 4.0))
                x += w
        for x in (-16.0, 4.0, 20.0):
            kit.lamp(x, (y0 + y1) / 2, z + 3.5, energy=300.0)

    # Illimani's three summits behind the city
    snow_peak(kit, -13.0, 22.0, 7.0, 27.0, rock, snow)
    snow_peak(kit, 3.0, 24.0, 7.0, 34.0, rock, snow)
    snow_peak(kit, 17.0, 18.0, 7.0, 25.0, rock, snow)

    # Mi Teleferico: towers, cable and cabins from the valley up the slope
    p0, p1 = (-21.0, -15.0, 9.0), (21.0, 17.0, 20.0)
    for t in (0.0, 0.5, 1.0):
        x, y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
        zt = p0[2] + (p1[2] - p0[2]) * t
        base = 0.0 if t == 0 else (TIERS[1][2] if t == 0.5 else TIERS[3][2])
        kit.box("cable_tower", (x, y, base), (0.6, 0.6, zt - base), M.steel, base=True)
        kit.box("tower_arm", (x, y, zt), (1.6, 0.4, 0.3), M.steel, base=True,
                rot=(0, 0, math.atan2(p1[1] - p0[1], p1[0] - p0[0]) + math.pi / 2))
    kit.beam("cable", p0, p1, 0.08, M.iron)
    yellow = kit.mat("teleferico_yellow", "#E8B82E", 0.5)
    for k, t in enumerate((0.22, 0.4, 0.62, 0.82)):
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t
        z = p0[2] + (p1[2] - p0[2]) * t
        kit.box("hanger", (x, y, z - 1.0), (0.08, 0.08, 1.0), M.iron, base=True)
        kit.box("cabin", (x, y, z - 2.6), (1.4, 1.4, 1.6), red if k % 2 == 0 else yellow, base=True)
        kit.box("cabin_window", (x, y, z - 2.0), (1.46, 1.46, 0.6), M.window_glow, base=True)
    kit.box("station", (p0[0], p0[1], 0.0), (5.0, 4.0, 6.0), kit.mat("station_white", "#E6E2DA", 0.7), base=True)

    for (x, y) in ((-4, -15), (4, -15), (-14, -15), (14, -15)):
        kit.lamp(x, y, 4.5)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-4, 1, "#3E78B8", "van"), (8, 0, "#E8C547"), (19, 1, "#C9302C", "bus")])
