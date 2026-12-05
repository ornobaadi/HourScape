"""Chennai: Kapaleeshwarar Temple, Mylapore, its gopuram rising over the
temple tank.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
a Dravidian gopuram (published ~ 37 m), a granite base of two storeys
with a central doorway, then a tapering stack of tiers crowded with
painted figures in bright colours, crowned by a barrel-vaulted roof with
a row of gilded kalasam finials; in front, the large stepped temple tank
with red-and-white striped walls and a small pillared pavilion
(neerazhi mandapam) in the middle of the water; coconut palms.
1 unit = 1.5 m."""
import math

from cities._common import lamps, three_wheeler, wash

CITY = {
    "id": "chennai",
    "title": "Kapaleeshwarar Temple",
    "places": ["chennai-in"],
    "lat": 13.0339, "lon": 80.2697, "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (2.5, 0, 12),
}

PAINT = ["#C8322A", "#2F6FA8", "#E2B23A", "#3E8F5A", "#E58A3A", "#F2EFE6", "#8A4FA0", "#3FA8B5"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("kapali_granite", "#9C968A", 0.85)
    stucco = kit.mat("kapali_stucco", "#E6DCC6", 0.8)
    red = kit.mat("tank_red", "#B8352B", 0.8)
    white = kit.mat("tank_white", "#F2EFE6", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("temple_court", (0, 11, 0), (40, 16, 0.07), kit.mat("kapali_court", "#D6C8AE"), base=True)

    gopuram(kit, 0.0, 12.0, granite, stucco, rnd)
    wash(kit, (0.0, 12.0, 0.0), 26.0, 7.0, energy=0.35)
    tank(kit, 0.0, -5.5, red, white, granite, stucco)
    # temple walls either side of the gopuram
    for sx in (-1, 1):
        kit.box("prakara", (sx * 12.5, 12.0, 0), (13.0, 1.2, 4.0), stucco, base=True)
        for k in range(6):
            kit.box("wall_stripe", (sx * (7.5 + k * 2.0), 11.38, 0.8), (0.9, 0.06, 2.6), red, base=True)
    for x, y in [(-22, -14), (-22, 2), (22, -12), (22, 4), (-18, 20), (18, 20), (-23, 14), (23, 15)]:
        kit.palm(x, y, rnd.uniform(0.85, 1.05))
    lamps(kit, ((-14, -16.5), (14, -16.5)))
    for x, lane, col in [(-13, 0, "#E2B23A"), (3, 1, "#2E8B45"), (14, 0, "#E2B23A")]:
        three_wheeler(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col)


def gopuram(kit, x, y, granite, stucco, rnd):
    e = kit.empty("Gopuram", (x, y, 0))
    w, d = 12.0, 6.5
    kit.box("base", (0, 0, 0), (w, d, 6.0), granite, e, base=True)
    kit.box("base_band", (0, 0, 2.9), (w + 0.2, d + 0.2, 0.4), granite, e, base=True)
    kit.opening("doorway", (0, -d / 2 + 0.3, 0), 2.6, 5.2, 0.38, kit.M.dark, e, pointed=False)
    paints = [kit.mat(f"kapali_paint_{c}", c, 0.7) for c in PAINT]
    z = 6.0
    tiers = 7
    for t in range(tiers):
        f = 1 - t / tiers
        tw, td, th = 2.0 + 10.0 * f, 1.6 + 4.6 * f, 1.9
        kit.box("tier", (0, 0, z), (tw, td, th), stucco, e, base=True)
        kit.box("tier_cornice", (0, 0, z + th - 0.25), (tw + 0.5, td + 0.5, 0.3), stucco, e, base=True)
        # a crowd of painted figures along the front and the right side
        n = max(2, int(tw / 0.9))
        for k in range(n):
            fx = -tw / 2 + 0.45 + k * (tw - 0.9) / max(1, n - 1)
            kit.box("figure", (fx, -td / 2 - 0.15, z + 0.2), (0.5, 0.3, 1.2), rnd.choice(paints), e, base=True)
        m = max(1, int(td / 0.9))
        for k in range(m):
            fy = -td / 2 + 0.45 + k * (td - 0.9) / max(1, m - 1)
            kit.box("figure", (tw / 2 + 0.15, fy, z + 0.2), (0.3, 0.5, 1.2), rnd.choice(paints), e, base=True)
        if t % 2 == 0:  # small window niches in the middle of each tier
            kit.opening("niche", (0, -td / 2 + 0.25, z + 0.25), 0.7, 1.2, 0.33, kit.M.dark, e, pointed=False)
        z += th
    # the barrel-vaulted crown (shala) with gilded kalasams
    kit.box("crown_base", (0, 0, z), (4.6, 2.6, 0.8), stucco, e, base=True)
    kit.cyl("barrel", (0, 0, z + 1.3), 1.3, 4.6, rnd.choice(paints), 16, e, rot=(0, math.pi / 2, 0))
    for sx in (-1, 1):
        kit.box("gable_end", (sx * 2.45, 0, z + 0.8), (0.3, 3.2, 2.2), stucco, e, base=True)
    for k in range(7):
        kx = -2.1 + k * 0.7
        kit.lathe("kalasam", [(0.22, 0), (0.28, 0.25), (0.14, 0.5), (0.18, 0.62), (0.0, 1.0)], kit.M.gold, 10,
                  (kx, 0, z + 2.5), e)


def tank(kit, x, y, red, white, granite, stucco):
    """Stepped tank with striped walls and the pavilion in the middle."""
    e = kit.empty("TempleTank", (x, y, 0))
    W, D = 30.0, 12.0
    for k in range(4):  # steps down to the water
        kit.box("step", (0, 0, 0), (W - k * 1.4, D - k * 1.4, 0.5 - k * 0.12), granite, e, base=True)
    kit.box("tank_water", (0, 0, 0.12), (W - 5.6, D - 5.6, 0.08), kit.M.water, e, base=True)
    for k in range(int(W / 1.5)):  # red-and-white striped parapet
        kit.box("stripe", (-W / 2 + 0.75 + k * 1.5, -D / 2 - 0.3, 0), (1.5, 0.5, 1.0), red if k % 2 else white, e,
                base=True)
    for k in range(int(D / 1.5)):
        kit.box("stripe", (W / 2 + 0.3, -D / 2 + 0.75 + k * 1.5, 0), (0.5, 1.5, 1.0), red if k % 2 else white, e,
                base=True)
    kit.box("mandapam_base", (0, 0, 0.2), (3.2, 3.2, 0.6), granite, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("pillar", (sx * 1.2, sy * 1.2, 0.8), (0.3, 0.3, 2.2), stucco, e, base=True)
    kit.box("mandapam_roof", (0, 0, 3.0), (3.6, 3.6, 0.35), stucco, e, base=True)
    kit.prism("mandapam_vimana", [(-1.4, -1.4), (1.4, -1.4), (1.4, 1.4), (-1.4, 1.4)], 1.8, red, z=3.35, parent=e,
              top_scale=0.3)
    kit.ico("mandapam_kalasam", (0, 0, 5.35), 0.25, kit.M.gold, e)
