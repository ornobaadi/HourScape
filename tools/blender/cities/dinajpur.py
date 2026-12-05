"""Dinajpur: Kantajew Temple (Kantaji Mandir), 1704-1752, the finest
terracotta temple in Bangladesh.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
a square, three-storey brick temple on a low stone plinth, every surface
covered in red-brown terracotta plaques; each storey has a curved (bangla)
cornice that droops towards the corners, three multi-cusped arched
entrances per side on the ground floor between thick brick piers, smaller
arches above, and a small top storey. Its nine spires fell in the 1897
earthquake and are not shown. Published base ~15.8 m square, ~15 m tall.
1 unit = 0.9 m."""
import math

from cities._common import lamps, wash
from cities.dhaka import RICKSHAW_COLOURS, rickshaw

CITY = {
    "id": "dinajpur",
    "title": "Kantajew Temple",
    "places": ["dinajpur-bd"],
    "lat": 25.7906, "lon": 88.6687, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 80,
    "target": (2.5, 0, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    clay = kit.mat("kantajew_terracotta", "#9C4F36", 0.92)
    clay_dark = kit.mat("kantajew_terracotta_dark", "#7E3E2B", 0.95)
    stone = kit.mat("kantajew_plinth", "#8D8577", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("courtyard", (0, 0, 0), (40, 30, 0.07), kit.mat("kantajew_court", "#C9B9A0"), base=True)
    # low enclosure wall with a gate in the front
    for (x, y), (w, d) in [((-12.5, -15), (15, 0.6)), ((12.5, -15), (15, 0.6)), ((0, 15), (40, 0.6)),
                           ((-20, 0), (0.6, 30)), ((20, 0), (0.6, 30))]:
        kit.box("enclosure", (x, y, 0), (w, d, 1.4), clay_dark, base=True)

    temple(kit, 0.0, 2.0, clay, clay_dark, stone)
    wash(kit, (0.0, 2.0, 1.2), 16.0, 9.0, energy=0.4)

    kit.box("pond", (14, -8, 0.07), (8, 6, 0.06), M.water, base=True)
    for x, y in [(-23, -10), (-23, 4), (-22, 18), (23, 10), (23, -2), (8, 19), (-8, 20)]:
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    for x, y in [(-16, -10), (16, 10)]:
        kit.palm(x, y, 0.9)
    lamps(kit, ((-14, -16.5), (14, -16.5)))
    for (x, y, yaw), col in zip([(-12, -21.2, -90), (2, -21.4, -90), (12, -23.8, 90)], RICKSHAW_COLOURS):
        rickshaw(kit, x, y, math.radians(yaw), col)


def bangla_cornice(kit, z, w, mat, parent, sag=0.9, t=0.7):
    """The curved Bengali cornice: a slab whose edges rise towards the middle
    of each side and droop at the corners (drawn as two shallow beams per
    side over a flat slab)."""
    kit.box("cornice_slab", (0, 0, z), (w + 0.6, w + 0.6, 0.35), mat, parent, base=True)
    h = w / 2 + 0.4
    for a in range(4):
        rot = a * math.pi / 2
        c, s = math.cos(rot), math.sin(rot)

        def p(u, dz):
            x, y = u, -h
            return (x * c - y * s, x * s + y * c, z + 0.35 + dz)

        kit.beam("cornice_curve", p(-h, -sag * 0.6), p(0, 0), t, mat, parent)
        kit.beam("cornice_curve", p(0, 0), p(h, -sag * 0.6), t, mat, parent)


def storey(kit, e, z, w, h, arches, clay, dark, arch_w, arch_h):
    kit.box("storey", (0, 0, z), (w, w, h), clay, e, base=True)
    # plaque bands across the faces
    for k in range(1, 4):
        kit.box("plaque_band", (0, 0, z + h * k / 4 - 0.1), (w + 0.06, w + 0.06, 0.2), dark, e, base=True)
    step = w / arches
    for i in range(arches):
        off = -w / 2 + step * (i + 0.5)
        kit.opening("arch", (off, -w / 2 + 0.3, z + 0.2), arch_w, arch_h, 0.38, kit.M.dark, e, pointed=False)
        kit.opening("arch", (w / 2 - 0.3, off, z + 0.2), arch_w, arch_h, 0.38, kit.M.dark, e,
                    rot=(0, 0, math.pi / 2), pointed=False)
    for i in range(arches + 1):  # thick piers between the arches
        off = -w / 2 + step * i
        kit.box("pier", (off, -w / 2 - 0.15, z), (0.9, 0.4, h - 0.3), dark, e, base=True)
        kit.box("pier", (w / 2 + 0.15, off, z), (0.4, 0.9, h - 0.3), dark, e, base=True)


def temple(kit, x, y, clay, dark, stone):
    e = kit.empty("KantajewTemple", (x, y, 0))
    kit.box("plinth", (0, 0, 0), (20.0, 20.0, 1.2), stone, e, base=True)
    kit.box("steps", (0, -10.6, 0), (6.0, 1.4, 0.6), stone, e, base=True)
    z = 1.2
    for w, h, arches, aw, ah in [(16.0, 6.0, 3, 2.6, 4.4), (11.0, 4.4, 3, 1.8, 3.0), (6.0, 3.2, 1, 1.6, 2.4)]:
        storey(kit, e, z, w, h, arches, clay, dark, aw, ah)
        bangla_cornice(kit, z + h, w, clay, e)
        z += h + 0.7
    kit.cyl("top_drum", (0, 0, z + 0.4), 1.4, 0.8, clay, 12, e)
    kit.lathe("top_finial", [(1.0, 0), (1.2, 0.5), (0.7, 1.2), (0.25, 1.8), (0, 2.4)], clay, 12, (0, 0, z + 0.8), e)
