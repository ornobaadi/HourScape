"""Sylhet: Ali Amjad's Clock on the north bank of the Surma, Keane Bridge's
humped steel trusses crossing behind it, country boats and rickshaws.

Checked against the Wikipedia photos this session (shapes and colours only):
the clock is a red square tower with large clock faces on four sides and a
small pyramid roof with a finial, rising out of an open pavilion with a
wide, low hipped roof of red corrugated iron on slender pillars (1872-74).
Keane Bridge (1936, ~350 m) is a grey steel truss bridge whose spans have
curved, humped top chords, on steel trestle piers. Dimensions not
verified; the clock is enlarged relative to the bridge to read as the hero."""
import math

from cities._common import lamps, wash
from cities.dhaka import RICKSHAW_COLOURS, rickshaw

CITY = {
    "id": "sylhet",
    "title": "Ali Amjad's Clock",
    "places": ["sylhet-bd"],
    "lat": 24.8919,
    "lon": 91.8697,
    "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.5, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("amjad_red", "#B8352B", 0.75)
    red_roof = kit.mat("amjad_roof", "#9C3A2C", 0.7)
    cream = kit.mat("amjad_trim", "#EDE6D6", 0.7)
    steel = kit.mat("keane_steel", "#79828A", 0.45)
    kit.set_walls(["#E8DDC6", "#D8C7A8", "#CFD6C8", "#E6D2C4", "#C9C2B2"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("ghat", (-4, -10.5, 0), (40, 15, 0.08), M.plaza, base=True)
    # the Surma, wide and brown-green, across the back of the tile
    surma = kit.mat("surma", "#6E8C83", 0.12)
    kit.box("river", (0, 10.0, 0.07), (52, 16, 0.06), surma, base=True)
    kit.box("bank_steps", (-4, 1.6, 0), (40, 1.2, 0.5), M.stone, base=True)

    clock_tower(kit, -7.0, -8.0, red, red_roof, cream)
    wash(kit, (-7.0, -8.0, 0.0), 23.0, 6.0, energy=0.8)
    keane_bridge(kit, 9.0, steel)

    # far bank: low town and trees
    for x in range(-24, 26, 5):
        if 4 < x < 14:
            continue
        kit.building(x, 22.0 + rnd.uniform(-1, 1), 4.4, 4.5, rnd.uniform(4, 9), rooftop_tank=0.4, stair_room=0.4)
    for _ in range(9):
        kit.tree(rnd.uniform(-24, 24), rnd.uniform(18.5, 19.5), rnd.uniform(0.8, 1.1))
    # near bank trees and stalls
    for x, y in [(-22, -6), (-18, 0), (20, -5), (23, -14), (-21, -15)]:
        kit.tree(x, y, rnd.uniform(0.9, 1.15))
    for x in (15.5, 19.5):
        kit.box("stall", (x, -11.5, 0), (3.0, 2.2, 2.2), kit.mat("stall_blue", "#3D6E9E"), base=True)
        kit.box("stall_awning", (x, -12.8, 2.2), (3.4, 0.9, 0.12), red_roof, base=True)
    # country boats (nouka)
    hull = "#6B4A32"
    for x, y, yaw in [(-15, 7, 0.2), (-3, 12, -0.1), (20, 6, 3.0)]:
        b = kit.boat(x, y, yaw, 5.5, hull, cabin=False)
        kit.shell("chhoi", (0, 0, 0.7), 0.9, kit.mat("chhoi_thatch", "#8A6A3E"), parent=b, sx=1.6, sy=1.0, sz=0.9,
                  part=1.0)
    lamps(kit, ((-16, -16.5), (2, -16.5), (18, -16.5), (2, -4)))
    for (x, y, yaw), col in zip([(-14, -21.2, -90), (-4, -21.4, -90), (8, -23.8, 90), (17, -23.6, 90)],
                                RICKSHAW_COLOURS):
        rickshaw(kit, x, y, math.radians(yaw), col)


def clock_tower(kit, x, y, red, roof, cream):
    """Open pavilion with a wide hipped corrugated roof, the square clock
    shaft rising through it, four clock faces, pyramid cap and finial."""
    e = kit.empty("AliAmjadsClock", (x, y, 0), scale=1.35)
    kit.box("plinth", (0, 0, 0), (8.6, 8.6, 0.7), cream, e, base=True)
    for i in range(4):
        for j in range(4):
            if 0 < i < 3 and 0 < j < 3:
                continue
            kit.box("pillar", (-3.6 + i * 2.4, -3.6 + j * 2.4, 0.7), (0.42, 0.42, 3.6), red, e, base=True)
    kit.box("ring_beam", (0, 0, 4.3), (8.2, 8.2, 0.4), red, e, base=True)
    # hipped roof: four sloping planes up to the shaft
    kit.prism("pavilion_roof", [(-5.4, -5.4), (5.4, -5.4), (5.4, 5.4), (-5.4, 5.4)], 2.2, roof, z=4.7, parent=e,
              top_scale=0.36)
    # corrugation ribs on the roof
    for k in range(-9, 10, 2):
        t = k / 10
        kit.beam("rib", (t * 5.4, -5.4, 4.72), (t * 1.95, -1.95, 6.88), 0.06, roof, e)
    # the shaft
    kit.box("shaft", (0, 0, 4.7), (2.8, 2.8, 9.6), red, e, base=True)
    for z in (9.0, 14.0):
        kit.box("band", (0, 0, z), (3.0, 3.0, 0.25), cream, e, base=True)
    face = kit.mat("clock_face", "#2C2B29", 0.4, "#FFF4D8", 1.6, night=True)
    rim = kit.mat("clock_rim", "#C9A24A", 0.35)
    hand = kit.mat("clock_hand", "#F2EFE6", 0.5)
    for f in range(4):
        a = f * math.pi / 2
        holder = kit.empty("face", (0, 0, 11.6), (0, 0, a), e)
        kit.cyl("rim", (0, -1.42, 0), 1.25, 0.12, rim, 32, holder, (math.pi / 2, 0, 0))
        kit.cyl("dial", (0, -1.49, 0), 1.08, 0.04, face, 32, holder, (math.pi / 2, 0, 0))
        for h in range(12):
            t = 2 * math.pi * h / 12
            kit.box("mark", (math.sin(t) * 0.86, -1.52, math.cos(t) * 0.86), (0.08, 0.02, 0.22), hand, holder,
                    rot=(0, t, 0))
        kit.box("hour_hand", (0.2, -1.54, 0.25), (0.08, 0.02, 0.6), hand, holder, rot=(0, -0.7, 0))
        kit.box("min_hand", (-0.05, -1.55, 0.42), (0.06, 0.02, 0.9), hand, holder, rot=(0, 0.1, 0))
    # railing gallery, pyramid cap, finial
    kit.box("gallery", (0, 0, 14.3), (3.4, 3.4, 0.2), cream, e, base=True)
    for i in range(9):
        for sx in (-1, 1):
            kit.box("baluster", (sx * 1.6, -1.6 + i * 0.4, 14.5), (0.06, 0.06, 0.55), cream, e, base=True)
            kit.box("baluster", (-1.6 + i * 0.4, sx * 1.6, 14.5), (0.06, 0.06, 0.55), cream, e, base=True)
    kit.prism("cap", [(-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6)], 1.9, roof, z=14.5, parent=e,
              top_scale=0.08)
    kit.cyl("finial", (0, 0, 17.0), 0.06, 1.4, kit.M.iron, 6, e)
    kit.ico("finial_ball", (0, 0, 16.5), 0.16, rim, e)


def keane_bridge(kit, x, steel):
    """Steel trusses with humped top chords crossing the river along Y,
    on steel trestle piers, with a ramp up from the near bank."""
    e = kit.empty("KeaneBridge", (x, 0, 0))
    deck_z, half = 5.2, 2.3
    spans = [(-1.5, 8.5), (8.5, 18.5), (18.5, 25.8)]
    for y0, y1 in spans:
        mid = (y0 + y1) / 2
        n = 8
        for side in (-1, 1):
            xs = side * half
            pts = []
            for i in range(n + 1):
                yy = y0 + (y1 - y0) * i / n
                hump = 2.0 + 2.4 * math.sin(math.pi * i / n)
                pts.append((yy, deck_z + hump))
            kit.beam("bottom_chord", (xs, y0, deck_z), (xs, y1, deck_z), 0.32, steel, e)
            for (ya, za), (yb, zb) in zip(pts, pts[1:]):
                kit.beam("top_chord", (xs, ya, za), (xs, yb, zb), 0.32, steel, e)
            for i, (yy, zz) in enumerate(pts):
                kit.beam("vertical", (xs, yy, deck_z), (xs, yy, zz), 0.18, steel, e)
                if i < n:
                    yn, zn = pts[i + 1]
                    if i < n / 2:
                        kit.beam("diagonal", (xs, yy, zz), (xs, yn, deck_z), 0.14, steel, e)
                    else:
                        kit.beam("diagonal", (xs, yy, deck_z), (xs, yn, zn), 0.14, steel, e)
        # top lateral bracing
        for i in range(1, n, 2):
            yy = y0 + (y1 - y0) * i / n
            zz = deck_z + 2.0 + 2.4 * math.sin(math.pi * i / n)
            kit.beam("brace", (-half, yy, zz), (half, yy, zz), 0.14, steel, e)
        kit.box("deck", (0, mid, deck_z - 0.25), (half * 2 + 0.3, y1 - y0, 0.3), kit.M.road, e, base=True)
        # trestle pier under the span joint
        for yy in (y0,) if y0 > 0 else ():
            for side in (-1, 1):
                kit.beam("pier_leg", (side * (half + 0.4), yy, 0), (side * half, yy, deck_z - 0.3), 0.4, steel, e)
            for zz in (1.5, 3.3):
                kit.beam("pier_tie", (-half - 0.3, yy, zz), (half + 0.3, yy, zz), 0.16, steel, e)
    # ramp from the street up to the deck on the near bank
    kit.beam("ramp", (0, -15.0, 0.25), (0, -1.5, deck_z - 0.1), half * 2 + 0.3, kit.M.road, e, d=0.4)
    for side in (-1, 1):
        kit.beam("ramp_rail", (side * half, -15.0, 1.1), (side * half, -1.5, deck_z + 0.8), 0.12, steel, e)
    for yy in (-11.0, -6.0):
        kit.box("ramp_pier", (0, yy, 0), (half * 2, 0.6, deck_z * (yy + 15.0) / 13.5), kit.M.stone, e, base=True)
