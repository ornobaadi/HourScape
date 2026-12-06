"""Reunion: Piton de la Fournaise.

Drawn from general knowledge of published photos, shapes and colours
only: one of the world's most active volcanoes, seen from the Pas de
Bellecombe lookout: the broad cone of the summit with the great
Dolomieu crater on top, its slopes of dark lava with rust-red and
ochre ash; in front the flat lava plain of the Enclos Fouque caldera
with the little scoria cone Formica Leo; a trail of fresh lava glowing
down the flank; the caldera's steep cliff edge with green scrub, the
lookout platform and its railing in the foreground. The national scene,
placed at Saint-Denis. 1 unit = 40 m."""
import math

from cities._common import hill, loft

CITY = {
    "id": "piton_fournaise",
    "national_of": "RE",
    "title": "Piton de la Fournaise",
    "places": ["saint-denis-re"],
    "lat": -21.2440, "lon": 55.7140, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 5, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    lava = kit.mat("old_lava", "#3B3634", 0.95)
    lava2 = kit.mat("lava_rust", "#7A4A36", 0.95)
    ash = kit.mat("ochre_ash", "#9C7A55", 0.95)
    glow = kit.mat("fresh_lava", "#5A2A1E", 0.6, "#FF6A1A", 8.0, night=True)
    scrub = kit.mat("bellecombe_scrub", "#5E7F45", 0.95)
    kit.diorama(52)
    kit.box("caldera_floor", (0, 3.0, 0), (52, 46.0, 0.05), kit.mat("caldera_floor", "#4A4442", 0.95), base=True)

    # the summit cone with the Dolomieu crater
    cx, cy = 3.0, 15.0
    n = 18
    jit = [1.0 + rnd.uniform(-0.06, 0.06) for _ in range(n)]
    outer = []
    for z, r in ((0.0, 22.0), (5.0, 17.5), (10.0, 13.0), (14.0, 9.6), (16.0, 8.4)):
        outer.append((z, [(cx + r * jit[k] * math.cos(2 * math.pi * k / n),
                           cy + r * 0.75 * jit[k] * math.sin(2 * math.pi * k / n)) for k in range(n)]))
    loft(kit, "fournaise_cone", outer, lava)
    for k in range(6):   # rust and ochre ash streaks down the slope
        a = math.radians(205 + k * 22)
        p0 = (cx + 8.6 * math.cos(a), cy + 6.4 * math.sin(a), 15.6)
        p1 = (cx + 20.0 * math.cos(a), cy + 15.0 * math.sin(a), 1.0)
        kit.beam("ash_streak", p0, p1, rnd.uniform(0.9, 1.4), rnd.choice([lava2, ash]), d=0.15)
    kit.cyl("crater_rim", (cx, cy, 16.0), 8.2, 0.3, lava2, 24)
    kit.cyl("crater_pit", (cx, cy, 16.1), 6.6, 0.3, kit.mat("crater_floor", "#2A2624", 0.95), 24)
    kit.cyl("crater_glow", (cx, cy, 16.2), 2.2, 0.2, glow, 16)
    # a fresh lava flow down the right flank, glowing at night
    pts = [(cx + 6.0, cy - 4.0, 15.2), (cx + 9.0, cy - 7.0, 11.0), (cx + 11.0, cy - 10.0, 6.0),
           (cx + 12.5, cy - 13.0, 1.5), (cx + 13.0, cy - 16.0, 0.1)]
    for p0, p1 in zip(pts, pts[1:]):
        kit.beam("lava_flow", p0, p1, 1.1, glow, d=0.35)
    # Formica Leo: the small red scoria cone on the plain
    hill(kit, "formica_leo", -10.0, 0.0, 4.0, 4.0, 3.0, lava2, rough=0.08, top=0.45, power=1.0)
    kit.cyl("formica_pit", (-10.0, 0.0, 3.0), 1.6, 0.1, lava, 16)
    for k in range(10):   # lava ropes and boulders on the plain
        x, y = rnd.uniform(-22, 22), rnd.uniform(-6, 6)
        if abs(x + 10) < 5:
            continue
        kit.ico("lava_boulder", (x, y, 0.3), rnd.uniform(0.5, 1.1), lava, squash=0.6)
    # the caldera cliff and the Pas de Bellecombe lookout in front
    kit.box("cliff", (0, -19.0, 0), (52, 14.0, 3.0), kit.mat("cliff_rock", "#5A524C", 0.95), base=True)
    kit.box("cliff_top", (0, -19.0, 3.0), (52, 14.0, 0.2), scrub, base=True)
    for k in range(18):
        x = -25 + k * 2.9 + rnd.uniform(-0.6, 0.6)
        kit.ico("cliff_scrub", (x, -12.4, 2.9), rnd.uniform(0.9, 1.4), rnd.choice([scrub, M.leaves[2]]), squash=0.7)
    kit.box("lookout", (-6.0, -13.6, 3.2), (10.0, 3.0, 0.3), kit.mat("lookout_deck", "#9B8C7A", 0.8), base=True)
    for k in range(11):
        kit.cyl("rail_post", (-11.0 + k * 1.0, -12.2, 3.5 + 0.6), 0.06, 1.2, M.pole, 6)
    kit.box("rail", (-6.0, -12.2, 4.6), (10.2, 0.08, 0.1), M.pole, base=True)
    for (x, y) in ((-20, -16), (-14, -20), (8, -16), (16, -22), (22, -15)):
        kit.conifer(x, y, rnd.uniform(0.7, 0.9))
    kit.box("car_park", (12.0, -19.0, 3.2), (16.0, 6.0, 0.06), M.road, base=True)
    kit.vehicle(9.0, -19.0, 0.0, "#F2F0EA", z=3.2)
    kit.vehicle(15.0, -19.0, 0.0, "#C9302C", z=3.2)
    kit.lamp(-6.0, -15.6, height=7.0)
