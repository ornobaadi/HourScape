"""Prague: Old Town Square with the Týn Church's twin spiky spires, the Old
Town Hall tower with the astronomical clock, pastel baroque houses.

Proportions from memory of published figures, not verified this session:
Týn towers ~80 m, each a square shaft carrying a steep dark spire ringed
by four smaller corner spires and gilded balls; Old Town Hall tower ~70 m
with a gallery and a pointed spire with four corner turrets.
Scale: 1 unit = 2.2 m."""
import math

from cities._common import lamps

CITY = {
    "id": "prague",
    "national_of": "CZ",
    "title": "Týn Church and Old Town Square",
    "places": ["prague-cz"],
    "lat": 50.0875,
    "lon": 14.4213,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}

S = 1 / 2.2
PASTELS = ["#EAD9A8", "#E8B9A0", "#BFD1C0", "#F1E7D2", "#D9C3E0", "#F0CF9A", "#C9D6E3"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("tyn_stone", "#B9AE9C", 0.85)
    slate = kit.mat("tyn_slate", "#2E3238", 0.6)
    kit.set_walls(PASTELS)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("square", (0, -3, 0), (52, 32, 0.06), kit.mat("cobbles", "#9C958A"), base=True)

    tyn(kit, 0.0, 15.0, stone, slate)
    town_hall(kit, 15.0, -2.0, stone, slate)
    # Týn School houses in front of the church, arcaded, with gables
    x = -12.0
    while x < 11:
        w = rnd.uniform(3.4, 4.4)
        kit.roofed(x + w / 2, 7.5, w - 0.15, 5.0, rnd.uniform(8, 10), "gable", roof_h=3.0, roof_mat=M.terracotta,
                   rot_z=math.pi / 2)
        x += w
    # baroque house rows along the left
    y = -16.0
    while y < 18:
        d = rnd.uniform(3.5, 4.5)
        kit.roofed(-22.8, y + d / 2, 5.4, d - 0.15, rnd.uniform(8, 11), "gable", roof_h=2.8, roof_mat=M.terracotta)
        y += d
    # Jan Hus memorial
    kit.box("hus_base", (-6, -6, 0), (5, 3, 1.0), stone, base=True)
    kit.box("hus", (-6, -6, 1.0), (3.6, 1.6, 2.2), kit.mat("hus_bronze", "#3E5A4E", 0.6), base=True)
    lamps(kit, ((-14, -16.5), (2, -16.5), (10, -10), (-14, 4)), height=4.5)
    kit.floodlight((6, -8, 0.6), (0, 15, 22), energy=16000, cone_deg=35)
    kit.floodlight((8, -10, 0.6), (15, -2, 18), energy=9000, cone_deg=35)
    kit.vehicle(-12, -21.2, 0, "#C8322A", "tram", roof="#F4F1EA")
    kit.vehicle(8, -23.8, math.pi, "#E8E4DA", "car")


def gothic_spire(kit, x, y, z, w, h, slate, parent=None):
    """Steep dark spire on a square base with four corner spirelets and
    gilded knobs: the Týn silhouette."""
    kit.prism("spire", [(x - w / 2, y - w / 2), (x + w / 2, y - w / 2), (x + w / 2, y + w / 2), (x - w / 2, y + w / 2)],
              h, slate, z=z, parent=parent, top_scale=0.06)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * w * 0.5, y + sy * w * 0.5
            kit.box("corner_base", (cx, cy, z), (0.9, 0.9, 1.4), slate, parent, base=True)
            kit.prism("corner_spire", [(cx - 0.45, cy - 0.45), (cx + 0.45, cy - 0.45), (cx + 0.45, cy + 0.45),
                                       (cx - 0.45, cy + 0.45)], h * 0.38, slate, z=z + 1.4, parent=parent, top_scale=0.05)
            kit.ico("knob", (cx, cy, z + 1.4 + h * 0.38), 0.16, kit.M.gold, parent)
    for k in range(4):  # small gilded spirelets halfway up each face
        a = k * math.pi / 2
        kit.ico("mid_knob", (x + math.cos(a) * w * 0.3, y + math.sin(a) * w * 0.3, z + h * 0.45), 0.13, kit.M.gold, parent)
    kit.ico("top_knob", (x, y, z + h + 0.2), 0.25, kit.M.gold, parent)


def tyn(kit, x, y, stone, slate):
    e = kit.empty("Tyn", (x, y, 0))
    kit.box("nave", (0, 2.0, 0), (12, 10, 14), stone, e, base=True)
    kit.gable("nave_roof", (0, 2.0, 14), 12, 10.4, 7.0, slate, e)
    for k in range(4):
        kit.opening("nave_win", (-4.5 + k * 3.0, -3.0 + 0.25, 4.0), 1.2, 6.0, 0.3, kit.M.window_glow, e)
    for sx in (-1, 1):
        tx = sx * 4.6
        tw = 4.4
        th = 44 * S
        kit.box("tower", (tx, -3.0, 0), (tw, tw, th), stone, e, base=True)
        for z in (th * 0.35, th * 0.7):
            kit.box("tower_band", (tx, -3.0, z), (tw + 0.2, tw + 0.2, 0.35), stone, e, base=True)
        kit.opening("tower_win", (tx, -3.0 - tw / 2 + 0.25, th * 0.75), 1.0, 2.6, 0.3, kit.M.dark, e)
        gothic_spire(kit, tx, -3.0, th, tw * 0.92, 36 * S, slate, e)
    kit.gable("gable_front", (0, -3.0, 14.0), 5.0, 0.8, 5.0, stone, e)


def town_hall(kit, x, y, stone, slate):
    e = kit.empty("TownHall", (x, y, 0))
    w = 4.6
    h = 52 * S
    kit.box("tower", (0, 0, 0), (w, w, h), stone, e, base=True)
    kit.box("chapel_bay", (-w / 2 - 0.5, 0, 6.0), (1.2, 2.4, 6.0), stone, e, base=True)
    kit.prism("chapel_roof", [(-w / 2 - 1.1, -1.2), (-w / 2 + 0.1, -1.2), (-w / 2 + 0.1, 1.2), (-w / 2 - 1.1, 1.2)], 2.0,
              slate, z=12.0, parent=e, top_scale=0.1)
    # the astronomical clock on the south face (towards -X/-Y corner, here -X)
    clock = kit.mat("orloj", "#2B4C8F", 0.4, "#FFE0A0", 1.6, night=True)
    gold = kit.M.gold
    f = kit.empty("orloj_face", (-w / 2 - 1.12, 0, 0), (0, 0, -math.pi / 2), e)
    kit.cyl("dial", (0, -0.05, 6.0), 1.0, 0.1, clock, 24, f, rot=(math.pi / 2, 0, 0))
    kit.cyl("dial_ring", (0, -0.02, 6.0), 1.15, 0.06, gold, 24, f, rot=(math.pi / 2, 0, 0))
    kit.cyl("calendar", (0, -0.05, 3.6), 0.85, 0.1, gold, 20, f, rot=(math.pi / 2, 0, 0))
    kit.box("gallery", (0, 0, h), (w + 1.2, w + 1.2, 0.5), stone, e, base=True)
    for k in range(5):
        for side in range(4):
            a = side * math.pi / 2
            px, py = -w / 2 - 0.4 + k * (w + 0.8) / 4, -w / 2 - 0.5
            kit.box("rail_post", (px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a), h + 0.5),
                    (0.15, 0.15, 0.6), stone, e, base=True)
    gothic_spire(kit, 0, 0, h + 0.5, w * 0.8, 6.5, slate, e)
