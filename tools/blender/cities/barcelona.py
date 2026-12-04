"""Barcelona: the Sagrada Família, Eixample blocks with chamfered corners.

Proportions from memory of published figures, not verified this session:
four bell towers on each of the Nativity and Passion facades (~98-112 m),
parabolic spindles pierced by spiral openings and topped by colourful
mosaic pinnacles; the central Tower of Jesus (~172.5 m) with its cross,
the Tower of Mary (~138 m) with a star, four Evangelist towers.
Scale: 1 unit = 4.3 m (Jesus tower ~40 units)."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "barcelona",
    "title": "Sagrada Família",
    "places": ["barcelona-es"],
    "lat": 41.4036,
    "lon": 2.1744,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}

S = 1 / 4.3


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("montjuic_stone", "#CDB28A", 0.85)
    stone_dark = kit.mat("nativity_stone", "#A88C66", 0.9)
    white = kit.mat("new_stone", "#E6DCCB", 0.8)
    mosaic = [kit.mat("trencadis_red", "#C8322A", 0.4), kit.mat("trencadis_gold", "#E0B23C", 0.35),
              kit.mat("trencadis_white", "#F4F1EA", 0.35), kit.mat("trencadis_green", "#2F8C5A", 0.4)]
    kit.set_walls(["#E9D9C0", "#E2C9A6", "#F0E4D0", "#D9B994"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("placa", (0, -2, 0), (44, 30, 0.06), M.plaza, base=True)
    kit.water(0, -14.0, 14, 5, z=0.07)   # the pond of Plaça de Gaudí in front of the Nativity facade

    sagrada(kit, 1.5, 3.0, stone, stone_dark, white, mosaic)
    # construction is still going on (2026): two tower cranes
    yellow = kit.mat("crane_yellow", "#E8B52A", 0.5)
    for (cx, cy, h, jib_a) in [(-9.0, 10.0, 44.0, 0.4), (12.0, 14.0, 38.0, 2.6)]:
        for dx in (-0.45, 0.45):
            for dy in (-0.45, 0.45):
                kit.box("crane_mast", (cx + dx, cy + dy, 0), (0.12, 0.12, h), yellow, base=True)
        for z in range(2, int(h), 2):
            kit.beam("crane_brace", (cx - 0.45, cy - 0.45, z - 2), (cx + 0.45, cy - 0.45, z), 0.06, yellow)
        e = kit.empty("crane_top", (cx, cy, h), (0, 0, jib_a))
        kit.box("jib", (5.0, 0, 0), (14.0, 0.6, 0.6), yellow, e, base=True)
        kit.box("counter_jib", (-3.0, 0, 0), (5.0, 0.6, 0.6), yellow, e, base=True)
        kit.box("counterweight", (-5.0, 0, -0.6), (1.4, 0.9, 1.0), kit.M.stone, e, base=True)
        kit.box("cab", (0.6, 0, -1.0), (1.0, 0.9, 1.0), kit.M.window_glow, e, base=True)
        kit.cyl("apex", (0, 0, 1.6), 0.25, 3.2, yellow, 4, e, r2=0.05)
        kit.ico("crane_light", (11.8, 0, 0.8), 0.15, kit.mat("crane_red", "#FF3030", 0.3, "#FF3030", 6.0, night=True), e)

    # Eixample: blocks with chamfered (xamfrà) corners on the sides
    for sx in (-1, 1):
        for y0 in (-14.0, 2.0):
            pts = [(-3, -6.5), (3, -6.5), (3, 6.5), (-3, 6.5)]
            ch = 1.2
            pts = [(-3 + ch, -6.5), (3 - ch, -6.5), (3, -6.5 + ch), (3, 6.5 - ch), (3 - ch, 6.5), (-3 + ch, 6.5),
                   (-3, 6.5 - ch), (-3, -6.5 + ch)]
            h = rnd.uniform(8, 11)
            kit.prism("eixample", [(sx * 22.5 + px, y0 + 6.5 + py) for px, py in pts], h, rnd.choice(M.buildings))
            kit.prism("eixample_roof", [(sx * 22.5 + px * 1.02, y0 + 6.5 + py * 1.02) for px, py in pts], 0.4, M.stone, z=h)
    for x in range(-18, 19, 4):
        if abs(x) > 8:
            kit.tree(x, -16.6, 0.8)
    for x, y in [(-8, -14), (8, -14), (-6, -11.5), (6, -11.5)]:
        kit.palm(x, y, 0.8)
    lamps(kit, ((-14, -16.8), (14, -16.8), (-14, 14), (14, 14)))
    for sx in (-1, 1):
        kit.floodlight((1.5 + sx * 10, -11, 0.5), (1.5, 3, 25), energy=16000, cone_deg=40)
    traffic(kit, [(-15, 0, "#1E1F22", "taxi", {"roof": "#F2C230"}), (-3, 1, "#C8322A", "bus"), (10, 0, "#E8E4DA")])


def spindle(kit, x, y, z0, h, r, stone, mosaic, parent, openings=True):
    """Gaudí bell tower: a parabolic spindle with spiral slots and a
    mosaic pinnacle (cross-topped bishop's mitre shape)."""
    prof = []
    for i in range(9):
        t = i / 8
        prof.append((r * (1 - t ** 1.9 * 0.82), z0 + h * 0.82 * t))
    kit.lathe("spindle", prof, stone, 16, (x, y, 0), parent)
    if openings:
        for i in range(14):  # spiral of window slots
            t = 0.12 + i * 0.05
            a = i * 0.9
            rr = r * (1 - t ** 1.9 * 0.82) + 0.02
            kit.box("slot", (x + math.cos(a) * rr, y + math.sin(a) * rr, z0 + h * 0.82 * t), (0.18, 0.3, 0.9),
                    kit.M.dark, parent, base=True, rot=(0, 0, a))
    zt = z0 + h * 0.82
    kit.lathe("pinnacle", [(r * 0.24, zt), (r * 0.42, zt + h * 0.05), (r * 0.3, zt + h * 0.12), (0.05, zt + h * 0.16)],
              mosaic[1], 12, (x, y, 0), parent)
    for k in range(4):
        a = k * math.pi / 2
        kit.ico("knob", (x + math.cos(a) * r * 0.34, y + math.sin(a) * r * 0.34, zt + h * 0.07), r * 0.1,
                mosaic[(k % 2) * 2], parent)
    kit.box("cross_v", (x, y, zt + h * 0.16), (0.12, 0.12, h * 0.05), mosaic[2], parent, base=True)


def sagrada(kit, x, y, stone, dark, white, mosaic):
    e = kit.empty("SagradaFamilia", (x, y, 0))
    # Latin cross body: nave along Y, transept along X
    kit.box("nave", (0, 4.0, 0), (12, 20, 12), white, e, base=True)
    kit.box("transept", (0, 0, 0), (26, 9, 12), white, e, base=True)
    for k in range(-5, 6):  # tree-like buttress pinnacles along the walls
        kit.cyl("pinnacle", (k * 2.3, -4.6, 12.8), 0.35, 1.8, stone, 6, e, r2=0.05)
    kit.gable("nave_roof", (0, 4.0, 12), 20, 12, 4.0, stone, e, rot=(0, 0, math.pi / 2))
    kit.gable("transept_roof", (0, 0, 12), 26, 9, 3.4, stone, e)
    # Nativity facade (towards the camera, -Y): portals and the four bell towers
    f = kit.empty("nativity", (0, -4.6, 0), (0, 0, 0), e)
    kit.box("portal_block", (0, -0.6, 0), (14, 1.4, 14), dark, f, base=True)
    for k in (-1, 0, 1):
        kit.opening("portal", (k * 4.0, -0.3, 0), 2.4 if k else 3.0, 8.0 if k else 10.0, 0.6, kit.M.dark, f)
        kit.lathe("portal_spire", [(1.4, 10.0 if k else 12.0), (0.1, (10.0 if k else 12.0) + 4.5)], dark, 8,
                  (k * 4.0, -1.0, 0), f)
    kit.ico("tree_of_life", (0, -1.0, 17.0), 1.3, kit.M.leaves[2], f, squash=1.6)
    for k, tx in enumerate((-6.0, -2.2, 2.2, 6.0)):
        h = (98 if k in (0, 3) else 112) * S
        spindle(kit, tx, -5.4, 0.0, h, 1.55, dark, mosaic, e)
    # Passion facade at the back: four more, paler, angular
    for k, tx in enumerate((-6.0, -2.2, 2.2, 6.0)):
        h = (98 if k in (0, 3) else 112) * S
        spindle(kit, tx, 13.0, 0.0, h, 1.45, white, mosaic, e, openings=False)
    # Evangelists, Mary, and the Tower of Jesus with its cross
    for (ex, ey) in [(-3.2, 1.0), (3.2, 1.0), (-3.2, 7.0), (3.2, 7.0)]:
        spindle(kit, ex, ey, 10.0, 135 * S - 10.0, 1.4, white, mosaic, e, openings=False)
    spindle(kit, 0, 9.5, 10.0, 138 * S - 10.0, 1.6, white, mosaic, e, openings=False)
    kit.ico("star_of_mary", (0, 9.5, 138 * S + 1.0), 0.8, kit.mat("mary_star", "#F4F1EA", 0.2, "#FFF6E0", 4.0, night=True), e)
    jz = 172.5 * S
    kit.lathe("jesus", [(2.6, 10.0), (2.4, 16), (2.0, 24), (1.4, 31), (0.8, jz - 4.0), (0.5, jz - 3.0)], white, 16,
              (0, 4.0, 0), e)
    cross = kit.mat("jesus_cross", "#F4F1EA", 0.3, "#FFFFFF", 3.0, night=True)
    kit.box("cross_v", (0, 4.0, jz - 3.0), (0.6, 0.6, 3.2), cross, e, base=True)
    for a in (0, math.pi / 2):
        kit.box("cross_h", (0, 4.0, jz - 1.4), (2.2, 0.6, 0.6), cross, e, base=True, rot=(0, 0, a))
