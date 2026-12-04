"""Osaka: Osaka Castle's main keep on its battered stone base above the
moat, cherry trees in the park.

Proportions from memory of published figures, not verified this session:
the keep (tenshukaku) is five storeys outside / eight inside, ~55 m
including the stone base; white walls, green copper roofs with chidori
(triangular) and karahafu (curved) gables, gilded tigers and the gold
shachihoko on the ridge. Scale: 1 unit = 1.9 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "osaka",
    "title": "Osaka Castle",
    "places": ["osaka-jp"],
    "lat": 34.6873,
    "lon": 135.5262,
    "tz_hours": 9,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("ishigaki", "#9A958A", 0.9)
    white = kit.mat("shikkui", "#F2F0EA", 0.75)
    copper = kit.mat("castle_copper", "#5E9F86", 0.5)
    gold = kit.mat("castle_gold", "#E0B23C", 0.3, "#FFD27A", 1.2, night=True)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # moat ring and the inner bailey
    kit.water(0, 3.0, 40, 36)
    kit.box("park", (0, 3.0, 0.02), (34, 30, 0.08), M.grass, base=True)
    kit.box("bridge", (0, -13.5, 0), (3.5, 6, 0.8), granite, base=True)
    keep(kit, 0.0, 5.0, granite, white, copper, gold)
    blossom = [kit.mat("sakura", "#F3B7C8"), kit.mat("sakura2", "#EFA2B8")]
    for x, y in [(-14, -9), (-10, -11), (11, -10), (14, -8), (-15, 14), (15, 15), (-12, 17), (12, 18)]:
        kit.cyl("trunk", (x, y, 1.0), 0.2, 2.0, M.trunk, 6)
        kit.ico("blossom", (x, y, 3.0), rnd.uniform(1.6, 2.1), rnd.choice(blossom), squash=0.85)
    for x in (-23, 23):
        for y in (-12, 0, 12):
            kit.conifer(x, y, 1.1)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-8, -6), (8, -6)), height=4.0)
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -8, 0.6), (0, 5, 18), energy=15000, cone_deg=45)
    traffic(kit, [(-14, 0, "#2B3550", "taxi", {"top": "#F2C230"}), (2, 1, "#E8E4DA"), (14, 0, "#3E7FB5", "bus")])


def karahafu(kit, e, x, y, z, w, copper, rot):
    """Curved (cusped) gable: a small arched hood."""
    kit.arch("karahafu", (x, y, z), w, 0.35, 1.2, copper, e, rot=rot, segs=10)


def keep(kit, x, y, granite, white, copper, gold):
    e = kit.empty("OsakaCastle", (x, y, 0))
    # battered stone base (ishigaki): a frustum
    kit.prism("ishigaki", [(-10, -8), (10, -8), (10, 8), (-10, 8)], 7.0, granite, parent=e, top_scale=0.86)
    for k in range(10):  # stone course lines
        kit.prism("course", [(-10 + k * 0.14, -8 + k * 0.11), (10 - k * 0.14, -8 + k * 0.11), (10 - k * 0.14, 8 - k * 0.11),
                             (-10 + k * 0.14, 8 - k * 0.11)], 0.06, kit.mat("course_line", "#7E7A70"), z=k * 0.7, parent=e,
                  top_scale=1.0)
    z = 7.0
    # five storeys, each smaller, each with a copper roof skirt and gables
    floors = [(15.0, 11.0, 4.0), (12.6, 9.2, 3.4), (10.6, 7.8, 3.2), (8.6, 6.4, 3.0), (6.8, 5.2, 3.2)]
    for i, (w, d, h) in enumerate(floors):
        kit.box("storey", (0, 0, z), (w, d, h), white, e, base=True)
        for k in range(int(w / 1.4)):  # windows
            kit.box("mado", (-w / 2 + 0.7 + k * 1.4, -d / 2 - 0.03, z + h * 0.35), (0.55, 0.08, h * 0.4),
                    kit.M.window_glow, e, base=True)
        if i >= 3:  # gilded tiger reliefs on the upper storeys
            for sx in (-1, 1):
                kit.box("tiger", (sx * w * 0.3, -d / 2 - 0.06, z + h * 0.25), (1.0, 0.1, 0.6), gold, e, base=True)
        zr = z + h
        ew = 1.5
        kit.prism("roof_skirt", [(-w / 2 - ew, -d / 2 - ew), (w / 2 + ew, -d / 2 - ew), (w / 2 + ew, d / 2 + ew),
                                 (-w / 2 - ew, d / 2 + ew)], 1.2, copper, z=zr, parent=e, top_scale=0.72)
        if i < 4:
            if i % 2 == 0:  # chidori (triangular) gables on the front
                kit.gable("chidori", (0, -d / 2 - 0.3, zr + 0.2), 3.6, 1.4, 1.6, copper, e)
                kit.box("chidori_face", (0, -d / 2 - 0.95, zr + 0.2), (3.0, 0.1, 1.0), white, e, base=True)
            else:
                karahafu(kit, e, 0, -d / 2 - 0.6, zr + 0.4, 3.0, copper, (0, 0, 0))
            for sx in (-1, 1):  # gables on the side faces too
                kit.gable("side_chidori", (sx * (w / 2 + 0.3), 0, zr + 0.2), 1.4, 3.0, 1.4, copper, e)
        z = zr + 1.2
    # top roof (irimoya) with gold ridge fish
    w, d = floors[-1][0], floors[-1][1]
    kit.gable("top_roof", (0, 0, z), w + 1.2, d + 1.6, 2.6, copper, e)
    kit.box("ridge", (0, 0, z + 2.6), (w * 0.7, 0.4, 0.3), gold, e, base=True)
    for sx in (-1, 1):
        kit.box("shachihoko", (sx * w * 0.35, 0, z + 2.6), (0.4, 0.45, 1.2), gold, e, base=True,
                rot=(0, sx * math.radians(-15), 0))
