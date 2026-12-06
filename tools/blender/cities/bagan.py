"""Myanmar: the temples and stupas of Bagan.

Drawn from the user's reference photo and general knowledge, shapes and
colours only: a wooded plain scattered with red-brick Buddhist monuments
of the 11th-13th centuries; bell-shaped stupas on stepped square
terraces (Shwesandaw type) and big temples with porches, receding roof
terraces and a tall corn-cob spire (sikhara) with a gilded finial
(Thatbyinnyu, Sulamani type); sugar palms and thick trees between them,
blue hills on the horizon, hot-air balloons at dawn. 1 unit = 2 m."""
import math

CITY = {
    "id": "bagan",
    "national_of": "MM",
    "title": "Temples of Bagan",
    "places": ["nyaung-u-mm"],
    "lat": 21.1717, "lon": 94.8585, "tz_hours": 6.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 3, 9),
}


def stupa(kit, x, y, s, brick, gold, terraces=3):
    """Bell stupa on stepped square terraces."""
    z, w = 0.06, 9.0 * s
    for k in range(terraces):
        h = 1.3 * s
        kit.box("stupa_terrace", (x, y, z), (w, w, h), brick, base=True)
        kit.box("terrace_rim", (x, y, z + h), (w + 0.2, w + 0.2, 0.2 * s), brick, base=True)
        z += h + 0.2 * s
        w *= 0.76
    r = w * 0.45
    kit.lathe("stupa_bell", [(r * 1.05, 0), (r * 1.1, 0.4 * s), (r, 1.6 * s), (r * 0.82, 2.8 * s),
                             (r * 0.55, 3.7 * s), (r * 0.3, 4.2 * s), (0, 4.4 * s)], brick, 20, loc=(x, y, z))
    kit.lathe("stupa_spire", [(r * 0.32, 0), (r * 0.25, 1.2 * s), (r * 0.12, 3.0 * s), (0, 4.4 * s)], gold, 12,
              loc=(x, y, z + 4.0 * s))
    for k in range(4):   # stairs up the middle of each side
        a = k * math.pi / 2
        kit.box("stupa_stair", (x + math.cos(a) * 4.5 * s, y + math.sin(a) * 4.5 * s, 0.06),
                (1.2 * s if k % 2 else 2.0 * s, 2.0 * s if k % 2 else 1.2 * s, 2.2 * s), brick, base=True,
                rot=(0, 0, 0))


def temple(kit, x, y, s, brick, plaster, gold):
    """A gu temple: a square hall with porches, receding roof terraces and
    a corn-cob spire."""
    w, h = 10.0 * s, 5.0 * s
    kit.box("temple_hall", (x, y, 0.06), (w, w, h), brick, base=True)
    for k in range(4):
        a = k * math.pi / 2
        px, py = x + math.cos(a) * w / 2, y + math.sin(a) * w / 2
        kit.box("porch", (px, py, 0.06), (3.0 * s, 3.0 * s, 3.8 * s), brick, base=True, rot=(0, 0, a))
        kit.gable("porch_roof", (px, py, 3.86 * s), 3.2 * s, 3.2 * s, 1.6 * s, brick, rot=(0, 0, a))
    kit.opening("temple_door", (x, y - w / 2 - 1.45 * s, 0.06), 1.2 * s, 2.6 * s, 0.2, kit.M.window_glow,
                pointed=True)
    z = 0.06 + h
    ww = w
    for k in range(3):
        ww *= 0.8
        kit.box("roof_terrace", (x, y, z), (ww, ww, 1.0 * s), brick, base=True)
        for cx in (-1, 1):
            for cy in (-1, 1):
                kit.cyl("terrace_stupa", (x + cx * ww / 2, y + cy * ww / 2, z + 1.0 * s + 0.4 * s), 0.3 * s,
                        0.8 * s, plaster, 8, r2=0.05)
        z += 1.0 * s
    r = ww * 0.42
    kit.lathe("sikhara", [(r, 0), (r * 1.02, 1.5 * s), (r * 0.9, 3.5 * s), (r * 0.68, 5.5 * s), (r * 0.42, 7.0 * s),
                          (r * 0.2, 7.8 * s), (0, 8.2 * s)], brick, 12, loc=(x, y, z))
    kit.lathe("finial", [(0.3 * s, 0), (0.2 * s, 1.0 * s), (0.08 * s, 2.4 * s), (0, 2.8 * s)], gold, 10,
              loc=(x, y, z + 7.8 * s))


def balloon(kit, x, y, z, s, col):
    m = kit.mat(f"balloon_{col}", col, 0.6)
    kit.lathe("balloon", [(0.5 * s, 0), (1.6 * s, 1.2 * s), (2.3 * s, 2.8 * s), (2.2 * s, 4.0 * s),
                          (1.5 * s, 5.0 * s), (0, 5.4 * s)], m, 14, loc=(x, y, z))
    kit.box("basket", (x, y, z - 1.4 * s), (0.8 * s, 0.8 * s, 0.7 * s), kit.M.trunk, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("bagan_brick", "#B5603C", 0.9)
    brick2 = kit.mat("bagan_brick_light", "#C77A4F", 0.9)
    plaster = kit.mat("bagan_plaster", "#E2D2B4", 0.85)
    gold = kit.mat("bagan_gold", "#D8A940", 0.3)
    plain = kit.mat("bagan_plain", "#B9A774", 0.95)
    kit.diorama(52)
    kit.box("plain", (0, 3.0, 0), (52, 46.0, 0.05), plain, base=True)
    kit.box("track", (0, -22.0, 0), (52, 5.0, 0.06), kit.mat("bagan_track", "#C9A57A", 0.95), base=True)

    temple(kit, 3.0, 8.0, 1.25, brick2, plaster, gold)        # the big temple, centre back
    stupa(kit, -13.0, -4.0, 1.0, brick, gold, terraces=4)     # a Shwesandaw-type stupa, front left
    stupa(kit, 16.0, -9.0, 0.6, brick2, gold)
    temple(kit, 17.0, 14.0, 0.7, brick, plaster, gold)
    temple(kit, -17.0, 16.0, 0.6, brick2, plaster, gold)
    stupa(kit, 4.0, -12.0, 0.45, brick, gold)
    stupa(kit, -4.0, 21.0, 0.45, brick2, gold)
    stupa(kit, 21.0, 2.0, 0.4, brick, gold)

    # trees and sugar palms between the monuments
    for (x, y) in ((-22, -12), (-6, -9), (-3, 0), (-21, 6), (-9, 8), (9, -4), (12, 3), (-9, 22), (10, 22),
                   (22, -16), (-20, 22), (24, 10), (-1, -17), (8, -17)):
        kit.tree(x, y, rnd.uniform(0.8, 1.1))
    for (x, y) in ((-17, -15), (-7, -15), (12, -15), (-24, 0), (24, -4), (-10, 12), (13, 8)):
        kit.palm(x, y, rnd.uniform(0.95, 1.15), lean=0.05)
    # blue hills on the horizon
    hills = kit.mat("bagan_hills", "#7F93A6", 0.95)
    for (x0, x1, h) in ((-26.0, -6.0, 6.0), (-12.0, 12.0, 8.5), (6.0, 26.0, 7.0)):
        kit.prism("hill", [(x0, 23.0), (x1, 23.0), (x1, 26.0), (x0, 26.0)], h, hills, top_scale=0.3)
    balloon(kit, -14.0, 10.0, 26.0, 1.0, "#C8553D")
    balloon(kit, 12.0, 20.0, 31.0, 0.8, "#E0A43A")

    # a horse cart and a scooter on the track, a few lamps, temples lit at night
    kit.vehicle(-10.0, -21.0, 0.0, "#6B4A32", "van")
    kit.vehicle(9.0, -23.0, math.pi, "#C9302C")
    for (x, y) in ((-6, -19.5), (10, -19.5)):
        kit.lamp(x, y, 4.5)
    for (tx, ty, tz, d) in ((3.0, 8.0, 10.0, 16.0), (-13.0, -4.0, 5.0, 12.0)):
        for ang in (-110, -30):
            a = math.radians(ang)
            kit.floodlight((tx + math.cos(a) * d, ty + math.sin(a) * d, 3.0), (tx, ty, tz), energy=2600 * (d / 14) ** 2,
                           cone_deg=45)
