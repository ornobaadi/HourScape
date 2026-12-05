"""Cape Town: Table Mountain's flat top with its "tablecloth" cloud, Lion's
Head, and the brightly painted houses of Bo-Kaap below.

Proportions from memory of published figures, not verified this session:
Table Mountain ~1,085 m with a ~3 km level plateau and sheer sandstone
cliffs; Lion's Head a sharp peak (~669 m) to the west. Heavily
compressed to fit the tile."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "cape_town",
    "national_of": "ZA",
    "title": "Table Mountain",
    "places": ["cape-town-za"],
    "lat": -33.9628,
    "lon": 18.4098,
    "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

BOKAAP = ["#E8417A", "#2E9E6A", "#F2C230", "#3C78C8", "#E0782F", "#8E5BC8", "#57C2C9", "#F2F0EA", "#C8322A"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    cliff = kit.mat("table_sandstone", "#8D8273", 0.95)
    cliff2 = kit.mat("table_sandstone2", "#A39686", 0.95)
    fynbos = kit.mat("fynbos", "#6F8A4E", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # lower slopes, then the long flat-topped massif with vertical cliffs
    kit.prism("slopes", [(-26, 4), (26, 4), (26, 26), (-26, 26)], 5.0, fynbos, top_scale=0.92)
    # the massif: an irregular cliff outline in two rock bands, scree at the foot
    front = [(-21 + k * 2.1, 11.0 + rnd.uniform(-0.9, 0.9)) for k in range(21)]
    back = [(23.5, 22.5), (-22.5, 23.0)]
    outline = front + back
    kit.prism("table_lower", outline, 9.0, cliff, z=5.0, top_scale=0.985)
    kit.prism("table_upper", [(px, py + 0.35) for px, py in outline], 7.0, cliff2, z=14.0, top_scale=0.99)
    kit.prism("table_top", [(px, py + 0.6) for px, py in outline], 0.6, fynbos, z=21.0, top_scale=0.99)
    for k in range(10):  # a few deep gullies and pinnacles break the face
        gx = -18 + k * 4.0 + rnd.uniform(-1, 1)
        kit.box("gully", (gx, 10.4, 6.0), (0.7, 0.6, rnd.uniform(9, 14)), kit.mat("gully_shadow", "#6E655A", 0.95),
                base=True)
    for _ in range(18):
        kit.ico("scree", (rnd.uniform(-21, 22), rnd.uniform(8.5, 10.5), 5.2), rnd.uniform(1.0, 1.8),
                rnd.choice([cliff, cliff2]), squash=0.55)
    # the tablecloth: a thin, flat cloud lying on the top and spilling over the edge
    cloud = kit.mat("tablecloth", "#F4F6F8", 0.9)
    for k in range(11):
        kit.ico("cloud", (-20 + k * 4.2, 17.5 + rnd.uniform(-1.5, 1.5), 21.9), rnd.uniform(3.2, 4.0), cloud, squash=0.22)
    for k in range(7):
        kit.ico("cloud_spill", (-17 + k * 5.6, 11.4, 20.6), rnd.uniform(1.6, 2.2), cloud, squash=0.45)
    # Lion's Head at the left
    kit.lathe("lions_head", [(7, 0), (5.5, 6), (3.5, 12), (2.2, 15.5), (1.0, 17.5), (0, 18)], fynbos, 14,
              (-19.5, 2.0, 0), sx=0.9, sy=0.8)
    kit.lathe("lions_head_top", [(2.5, 13.5), (1.4, 16.6), (0, 18.2)], cliff2, 12, (-19.5, 2.0, 0))
    # Bo-Kaap: flat-roofed, brightly painted, with parapet steps
    flat = [kit.mat(f"bokaap{i}", c, 0.7) for i, c in enumerate(BOKAAP)]
    for row, y in enumerate((-12.0, -5.0)):
        x = -14.0 + row * 1.5
        i = row * 3
        while x < 24:
            w = rnd.uniform(2.6, 3.4)
            h = rnd.uniform(3.6, 5.0)
            mat = flat[i % len(flat)]
            kit.box("house", (x + w / 2, y, 0), (w - 0.12, 5.0, h), mat, base=True)
            kit.box("parapet", (x + w / 2, y - 2.45, h), (w - 0.12, 0.3, 0.6), mat, base=True)
            kit.box("door", (x + w / 2, y - 2.53, 0), (0.7, 0.08, 1.8), kit.M.dark, base=True)
            kit.box("window", (x + w / 2 + 0.7, y - 2.53, 1.4), (0.6, 0.08, 0.9), kit.M.window_glow, base=True)
            x += w
            i += 1
    for x, y in [(-6, -16.5), (8, -16.5), (20, -16.5)]:
        kit.tree(x, y, 0.8)
    lamps(kit, ((-10, -16.5), (2, -16.5), (14, -16.5)), height=4.0)
    wash(kit, (0.0, 16.0, 5.0), 16.0, 22.0, energy=0.7)
    traffic(kit, [(-14, 0, "#E8E4DA", "van"), (0, 1, "#C8322A"), (12, 0, "#2E62B5", "bus")])
