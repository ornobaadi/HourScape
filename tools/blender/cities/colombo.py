"""Colombo: the Lotus Tower (Nelum Kuluna) over Beira Lake: a green shaft
rising to a pink-purple lotus bud and a slender mast, a white base
building, palms, red tuk-tuks.

Checked against the Wikipedia photo this session (shape and colour only):
deep green tapering shaft; a magenta-to-purple bud of petals two-thirds
of the way up; a white and green mast above; a low white podium at its
foot by the water. From the article: 356 m, completed 2019. Proportions
of the bud and mast from the photo, not measured.
Scale: 1 unit = 6.0 m (tower ~59 units). Rights: see PROVENANCE.md."""
import math

from cities._common import lamps, three_wheeler

CITY = {
    "id": "colombo",
    "national_of": "LK",
    "title": "Lotus Tower",
    "places": ["colombo-lk"],
    "lat": 6.9271,
    "lon": 79.8580,
    "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 26),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    green = kit.mat("lotus_green", "#2E8A4E", 0.45, "#7CF0A0", 0.6, night=True)
    pink = kit.mat("lotus_pink", "#B8327E", 0.4, "#FF6FC0", 2.2, night=True)
    purple = kit.mat("lotus_purple", "#7A2E8C", 0.4, "#C878FF", 1.6, night=True)
    white = kit.mat("lotus_white", "#F2F1EC", 0.6)
    kit.set_walls(["#F0E9DA", "#E4DDCC", "#D9E3E0", "#F2DFC9", "#CFD9E2"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    lake = kit.mat("beira", "#4F8C8A", 0.12)
    kit.box("beira_lake", (-10.0, 4.0, 0.07), (32, 30, 0.06), lake, base=True)
    kit.box("promenade", (0, -13.5, 0), (52, 8, 0.06), M.plaza, base=True)

    tower(kit, 8.0, 5.0, green, pink, purple, white)
    # floodlit from below at night, the bud glows by itself
    for ang in (-120, -60, -10):
        a = math.radians(ang)
        kit.floodlight((8 + math.cos(a) * 14, 5 + math.sin(a) * 14, 1.0), (8, 5, 22), energy=26000, cone_deg=30)

    for x in range(-24, 26, 6):  # palms along the promenade
        kit.palm(x + rnd.uniform(-1, 1), -15.5, rnd.uniform(0.85, 1.05))
    for x, y in [(-25, 21), (-18, 21.5), (-9, 21), (23, -8), (22, 15)]:
        kit.palm(x, y, rnd.uniform(0.9, 1.1))
    for x in (-22.0, -14.0):
        kit.building(x, 22.5, 6.0, 5.0, rnd.uniform(8, 14), rooftop_tank=0.3, stair_room=0.4)
    for b, y in [(-16, 0), (-6, 8), (-14, 12)]:
        kit.boat(b, y, rnd.uniform(0, 3), 4.0, "#F2EFE6", cabin=False)
    lamps(kit, ((-16, -16.5), (-2, -16.5), (14, -16.5)))
    for x, lane in [(-15, 0), (-6, 1), (3, 0), (15, 1)]:
        three_wheeler(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, "#C8322A")
    kit.vehicle(21, -21.2, 0, "#2B6BB5", "bus")


def tower(kit, x, y, green, pink, purple, white):
    e = kit.empty("LotusTower", (x, y, 0))
    # white podium: a broad low building like a flower's pot
    kit.lathe("podium", [(9.0, 0), (9.0, 2.6), (8.4, 3.2), (7.2, 3.4)], white, 32, (0, 0, 0), e)
    kit.lathe("podium_glass", [(9.02, 0.8), (9.02, 2.2)], kit.M.window_glow, 32, (0, 0, 0), e, caps=False)
    # the stem: green, tapering with a slight flare at the foot
    stem = [(3.6, 3.4), (2.6, 6.0), (2.2, 12.0), (1.9, 22.0), (1.7, 30.0), (1.6, 34.0)]
    kit.lathe("stem", stem, green, 24, (0, 0, 0), e)
    # the bud: petals in pink, the core in purple
    zb = 34.0
    bud = [(1.6, zb), (2.6, zb + 1.2), (3.3, zb + 3.0), (3.4, zb + 4.8), (3.0, zb + 6.6), (2.1, zb + 8.2),
           (1.1, zb + 9.4), (0.7, zb + 10.0)]
    kit.lathe("bud_core", [(r * 0.94, z) for r, z in bud], purple, 24, (0, 0, 0), e)
    n = 10
    for k in range(n):  # petals: curved slats standing proud of the core
        a = 2 * math.pi * k / n
        c, s = math.cos(a), math.sin(a)
        pts = [(c * r, s * r, z) for r, z in bud[1:]]
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("petal", p0, p1, 1.2, pink, e, d=0.22)
    # the mast
    kit.cyl("mast_base", (0, 0, zb + 11.0), 0.7, 2.0, white, 16, e, r2=0.55)
    kit.cyl("mast", (0, 0, zb + 17.0), 0.5, 10.0, green, 12, e, r2=0.28)
    kit.cyl("mast_top", (0, 0, zb + 23.5), 0.26, 3.0, white, 8, e, r2=0.08)
    kit.ico("beacon", (0, 0, zb + 25.1), 0.16, kit.mat("beacon_red", "#D02A2A", 0.4, "#FF4040", 6.0, night=True), e)
