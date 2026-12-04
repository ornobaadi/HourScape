"""Saint Petersburg: the Church of the Savior on Spilled Blood on the
Griboyedov Canal, pastel neoclassical facades.

Proportions from memory of published figures, not verified this session:
central tented (shatyor) tower ~81 m; five onion domes (one gilded, the
others enamelled in jewel colours, stripes and scales), a tall bell tower
over the spot of the assassination at the canal end; red-brown brick
with white trim and kokoshnik gables. Scale: 1 unit = 2.7 m."""
import math

from cities._common import lamps

CITY = {
    "id": "st_petersburg",
    "title": "Church of the Savior on Spilled Blood",
    "places": ["st-petersburg-ru", "saint-petersburg-ru"],
    "lat": 59.9400,
    "lon": 30.3289,
    "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}

S = 1 / 2.7


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("savior_brick", "#A8543C", 0.85)
    white = kit.mat("savior_white", "#EFEBE0", 0.75)
    kit.set_walls(["#E9D58E", "#D9A3A0", "#BFD1C9", "#E8C9A6", "#C9D6E3"])
    kit.diorama(52)
    kit.water(-4.0, -10.0, 8, 32, z=0.07)    # Griboyedov Canal (above the embankment slab: no coplanar faces)
    for sx in (-1, 1):
        kit.box("granite_quay", (-4.0 + sx * 4.3, -10.0, 0), (0.6, 32, 0.8), kit.mat("quay_granite", "#8E7A72"),
                base=True)
    kit.box("embankment", (10, -4, 0), (28, 40, 0.06), M.plaza, base=True)
    church(kit, 7.0, 6.0, brick, white)
    # pastel neoclassical blocks across the canal
    y = -18.0
    while y < 20:
        d = rnd.uniform(6, 8)
        kit.building(-18.0, y + d / 2, 12, d - 0.4, rnd.uniform(9, 12), rooftop_tank=0, stair_room=0)
        y += d
    kit.box("bridge", (-4.0, -14.0, 0.6), (10, 4, 0.5), kit.mat("quay_granite", "#8E7A72"), base=True)
    for x, y in [(20, -12), (22, -4), (21, 18)]:
        kit.tree(x, y, 0.95)
    lamps(kit, ((1.5, -16), (1.5, -4), (1.5, 8), (-9.5, -6)), height=4.0)
    kit.floodlight((16, -8, 0.6), (7, 6, 18), energy=15000, cone_deg=45)
    kit.floodlight((2, -10, 0.6), (5, 1, 14), energy=10000, cone_deg=45)
    kit.boat(-4.0, -20, math.pi / 2, 6.0, "#F4F1E6")


def striped_onion(kit, x, y, z, r, h, a_hex, b_hex, parent, bands=4):
    a = kit.mat(f"enamel_{a_hex}", a_hex, 0.35)
    b = kit.mat(f"enamel_{b_hex}", b_hex, 0.35)
    kit.onion("onion", (x, y, z), r, h, a, 16, parent)
    for k in range(bands):
        t0 = 0.12 + k * 0.16
        kit.lathe("stripe", [(r * (1.0 + 0.07 * math.sin(math.pi * (t0 + 0.04) * 1.5)), z + h * t0),
                             (r * (1.0 + 0.06 * math.sin(math.pi * (t0 + 0.08) * 1.5)) * (1 - t0 * 0.6), z + h * (t0 + 0.07))],
                  b, 16, (x, y, 0), parent, caps=False)
    kit.cyl("cross", (x, y, z + h + 0.5), 0.05, 1.0, kit.M.gold, 6, parent)


def church(kit, x, y, brick, white):
    e = kit.empty("SpilledBlood", (x, y, 0))
    kit.box("body", (0, 0, 0), (14, 12, 9.0), brick, e, base=True)
    for z in (3.0, 6.0):
        kit.box("trim", (0, 0, z), (14.2, 12.2, 0.3), white, e, base=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, 9.0), (0, 0, f * math.pi / 2), e)
        for k in (-1, 0, 1):  # kokoshnik gables along the top of each facade
            kit.arch("kokoshnik", (k * 3.8, -(6.0 if f % 2 == 0 else 7.0) + 0.0, 0.2), 3.0, 0.45, 0.4, white, face, segs=10)
        kit.opening("window", (0, -(6.0 if f % 2 == 0 else 7.0) + 0.25, -6.5), 1.4, 3.4, 0.3, kit.M.window_glow, face)
    # central tented tower
    kit.cyl("drum", (0, 0, 9.0 + 3.0), 3.2, 6.0, brick, 8, e)
    kit.cyl("drum_trim", (0, 0, 14.8), 3.4, 0.4, white, 8, e)
    tent = kit.mat("tent_enamel", "#E0DDD2", 0.5)
    kit.lathe("tent", [(3.0, 15.0), (2.4, 19.0), (1.5, 23.5), (0.7, 26.0)], tent, 8, (0, 0, 0), e)
    for k in range(8):  # coloured lucarnes up the tent
        a = 2 * math.pi * (k + 0.5) / 8
        kit.box("lucarne", (math.cos(a) * 2.3, math.sin(a) * 2.3, 18.5), (0.6, 0.25, 0.9),
                kit.mat("lucarne_green", "#2F8C5A", 0.4), e, base=True, rot=(0, 0, a + math.pi / 2))
    kit.onion("tent_onion", (0, 0, 26.0), 0.9, 1.8, kit.M.gold, 12, e)
    kit.cyl("tent_cross", (0, 0, 28.3), 0.06, 1.0, kit.M.gold, 6, e)
    # four corner onions in jewel colours and the golden one over the apse
    for (dx, dy, a_hex, b_hex) in [(-4.6, -4.2, "#2E7FB8", "#F4F1EA"), (4.6, -4.2, "#2F8C5A", "#E0B23C"),
                                   (-4.6, 4.2, "#C8322A", "#F4F1EA"), (4.6, 4.2, "#E0B23C", "#2F8C5A")]:
        kit.cyl("small_drum", (dx, dy, 9.0 + 2.0), 1.4, 4.0, brick, 12, e)
        kit.cyl("small_trim", (dx, dy, 12.9), 1.55, 0.3, white, 12, e)
        striped_onion(kit, dx, dy, 13.0, 1.55, 3.2, a_hex, b_hex, e)
    kit.cyl("apse_drum", (6.5, 0, 9.0 + 1.5), 1.6, 3.0, brick, 12, e)
    kit.onion("apse_onion", (6.5, 0, 12.0), 1.7, 3.2, kit.M.gold, 16, e)
    # the bell tower at the canal end, over the place of the assassination
    bx = -9.0
    kit.box("bell_tower", (bx, -3.0, 0), (4.0, 4.0, 16.0), brick, e, base=True)
    for z in (5.0, 10.0):
        kit.box("bt_trim", (bx, -3.0, z), (4.2, 4.2, 0.3), white, e, base=True)
    kit.opening("bell_arch", (bx, -5.0 + 0.25, 11.0), 1.6, 3.4, 0.3, kit.M.dark, e)
    kit.cyl("bt_drum", (bx, -3.0, 17.0), 1.3, 2.0, brick, 8, e)
    kit.onion("bt_crown", (bx, -3.0, 18.0), 1.5, 3.0, kit.M.gold, 16, e)
    kit.cyl("bt_cross", (bx, -3.0, 21.5), 0.06, 1.0, kit.M.gold, 6, e)
