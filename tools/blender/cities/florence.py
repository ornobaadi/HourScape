"""Florence: the Duomo (Santa Maria del Fiore) with Brunelleschi's dome,
Giotto's Campanile, terracotta rooftops.

Proportions from memory of published figures, not verified this session:
octagonal dome ~45 m inside / ~54 m outside across, ~114.5 m to the top of
the lantern; red brick tiles with eight white marble ribs over a tall
octagonal drum with round windows; nave clad in white, green and pink
marble panels; campanile ~84.7 m, ~14.5 m square, with Gothic windows
growing larger towards the top. Scale: 1 unit = 3.2 m, nave shortened."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "florence",
    "title": "Florence Cathedral",
    "places": ["florence-it"],
    "lat": 43.7731,
    "lon": 11.2560,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}

S = 1 / 3.2


def octagon(r, rot=math.pi / 8):
    return [(math.cos(rot + k * math.pi / 4) * r, math.sin(rot + k * math.pi / 4) * r) for k in range(8)]


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("carrara", "#F2EEE6", 0.6)
    green = kit.mat("prato_green", "#3E6B57", 0.6)
    pink = kit.mat("maremma_pink", "#D9A49A", 0.6)
    tile = kit.mat("cotto_dome", "#B5522F", 0.8)
    kit.set_walls(["#E8CFA6", "#E0B88A", "#EDDCBC", "#D9A97E", "#F0E2C4"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("piazza", (0, -1, 0), (40, 30, 0.06), kit.mat("pietra_forte", "#BDB3A3"), base=True)

    duomo(kit, 3.0, 2.0, white, green, pink, tile)
    campanile(kit, -12.5, -8.5, white, green, pink)

    # terracotta roofs of the centro storico on the edges
    for sx in (-1, 1):
        y = -16.0
        while y < 22:
            d = rnd.uniform(4.0, 5.5)
            kit.roofed(sx * 23.0, y + d / 2, 5.0, d - 0.3, rnd.uniform(6, 9), "hip", roof_h=1.4, roof_mat=M.terracotta)
            y += d
    for x in (-18, -10, 10):
        kit.roofed(x, 23.5, 7, 4.0, rnd.uniform(6, 8), "hip", roof_h=1.4, roof_mat=M.terracotta)
    lamps(kit, ((-16, -16.5), (0, -16.5), (16, -16.5), (-16, 12)), height=4.0)
    kit.floodlight((14, -10, 0.6), (3, 2, 20), energy=15000, cone_deg=45)
    kit.floodlight((-4, -14, 0.6), (-12.5, -8.5, 14), energy=10000, cone_deg=40)
    traffic(kit, [(-12, 0, "#E8E4DA"), (2, 1, "#F2F0EA", "taxi"), (14, 0, "#3B6FB5", "bus")])


def panels(kit, parent, w, h, z0, face_y, cols, rows, white, green, pink):
    """Polychrome marble: green frames on white, pink inlays."""
    for i in range(cols + 1):
        kit.box("pilaster", (-w / 2 + i * w / cols, face_y - 0.06, z0), (0.22, 0.12, h), green, parent, base=True)
    for j in range(rows + 1):
        kit.box("string", (0, face_y - 0.06, z0 + j * h / rows - 0.1), (w, 0.12, 0.2), green, parent, base=True)
    for i in range(cols):
        for j in range(rows):
            if (i + j) % 2 == 0:
                kit.box("inlay", (-w / 2 + (i + 0.5) * w / cols, face_y - 0.05, z0 + (j + 0.35) * h / rows),
                        (w / cols * 0.4, 0.1, h / rows * 0.3), pink, parent, base=True)


def duomo(kit, x, y, white, green, pink, tile):
    e = kit.empty("Duomo", (x, y, 0))
    # nave and aisles (shortened), running towards -X, apse/tribunes around the drum
    kit.box("nave", (-9.0, 0, 0), (16, 12, 10.0), white, e, base=True)
    kit.gable("nave_roof", (-9.0, 0, 10.0), 16, 8.0, 2.4, kit.M.terracotta, e)
    kit.box("aisle_roof", (-9.0, 0, 7.0), (16, 12.4, 0.4), kit.M.terracotta, e, base=True)
    side = kit.empty("nave_side", (-9.0, 0, 0), (0, 0, 0), e)
    panels(kit, side, 16, 9.0, 0.4, -6.0, 6, 3, white, green, pink)
    # west facade (neo-Gothic) on the -X end
    fac = kit.empty("facade", (-17.05, 0, 0), (0, 0, -math.pi / 2), e)
    panels(kit, fac, 12, 11, 0.4, 0, 4, 3, white, green, pink)
    kit.box("facade_top", (0, 0, 0), (12.4, 0.5, 13.5), white, fac, base=True)
    kit.cyl("rose", (0, -0.3, 9.2), 1.4, 0.2, kit.M.window_glow, 20, fac, rot=(math.pi / 2, 0, 0))
    for k in (-1, 0, 1):
        kit.opening("portal", (k * 3.8, 0.3, 0), 1.4 if k else 2.2, 3.6 if k else 5.0, 0.6, kit.M.dark, fac)
    kit.gable("facade_gable", (0, 0, 13.5), 6, 0.6, 2.0, white, fac)
    # the octagonal crossing: tribunes, drum with oculi, dome with ribs, lantern
    for k in range(3):
        a = math.pi / 2 * (k - 1)
        tx, ty = 7.5 * math.cos(a) + 1.0, 7.5 * math.sin(a)
        kit.prism("tribune", [(tx + px, ty + py) for px, py in octagon(4.6)], 8.0, white, parent=e)
        kit.prism("tribune_roof", [(tx + px, ty + py) for px, py in octagon(4.8)], 1.6, kit.M.terracotta, z=8.0,
                  parent=e, top_scale=0.4)
    R = 54 * S / 2
    kit.prism("crossing", octagon(R * 1.02), 13.0, white, parent=e)
    kit.prism("drum", octagon(R), 4.0, white, z=13.0, parent=e)
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4 + math.pi / 8
        rr = R * math.cos(math.pi / 8)
        kit.cyl("oculus", (math.cos(a) * rr, math.sin(a) * rr, 15.0), 0.75, 0.3, green, 16, e,
                rot=(math.pi / 2, 0, a + math.pi / 2))
    kit.prism("drum_cornice", octagon(R + 0.35), 0.5, white, z=17.0, parent=e)
    # pointed-profile dome: stacked octagonal rings
    zd = 17.5
    dh = 12.5
    rings = 9
    prev = None
    for i in range(rings + 1):
        t = i / rings
        # pointed fifth profile (sesto acuto): steeper than a hemisphere
        rr = R * math.sqrt(max(0.0, 1 - t ** 1.6)) * (1 - 0.82 * t ** 3) + 0.0
        rr = max(rr, R * 0.2)
        zz = zd + dh * t
        if prev is not None:
            pz, pr = prev
            kit.prism("dome_ring", octagon(pr), zz - pz, tile, z=pz, parent=e, top_scale=rr / pr)
        prev = (zz, rr)
    # the eight white marble ribs on the corners
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4
        pts = []
        for i in range(rings + 1):
            t = i / rings
            rr = max(R * math.sqrt(max(0.0, 1 - t ** 1.6)) * (1 - 0.82 * t ** 3), R * 0.2)
            pts.append((math.cos(a) * (rr + 0.1), math.sin(a) * (rr + 0.1), zd + dh * t))
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("rib", p0, p1, 0.45, white, e)
    zt = zd + dh
    kit.prism("lantern_base", octagon(R * 0.22), 0.6, white, z=zt, parent=e)
    kit.prism("lantern", octagon(R * 0.17), 2.6, white, z=zt + 0.6, parent=e)
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4
        kit.beam("buttress", (math.cos(a) * R * 0.24, math.sin(a) * R * 0.24, zt + 0.6),
                 (math.cos(a) * R * 0.15, math.sin(a) * R * 0.15, zt + 2.8), 0.25, white, e)
    kit.prism("lantern_cone", octagon(R * 0.17), 2.4, white, z=zt + 3.2, parent=e, top_scale=0.15)
    kit.ico("golden_ball", (0, 0, zt + 6.0), 0.45, kit.M.gold, e)
    kit.cyl("cross", (0, 0, zt + 6.9), 0.06, 1.0, kit.M.gold, 6, e)


def campanile(kit, x, y, white, green, pink):
    e = kit.empty("Campanile", (x, y, 0))
    w = 14.5 * S
    h = 78 * S
    kit.box("tower", (0, 0, 0), (w, w, h), white, e, base=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        panels(kit, face, w, h, 0.0, -w / 2, 2, 6, white, green, pink)
        # windows grow towards the top: paired, then triple, then tall triple
        for z, ww, hh in [(h * 0.48, 0.5, 2.2), (h * 0.62, 0.5, 2.2), (h * 0.77, 0.6, 2.6), (h * 0.88, 0.75, 3.4)]:
            for k in (-1, 0, 1) if ww > 0.55 else (-1, 1):
                kit.opening("gothic_win", (k * w * 0.22, -w / 2 + 0.25, z), ww, hh, 0.35, kit.M.dark, face)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("corner_buttress", (sx * w / 2, sy * w / 2, 0), (0.55, 0.55, h), white, e, base=True)
    kit.box("cornice", (0, 0, h), (w + 0.8, w + 0.8, 0.6), white, e, base=True)
    for k in range(int(w / 0.6)):
        for fy in (-1, 1):
            kit.box("merlon", (-w / 2 + 0.3 + k * 0.6, fy * (w / 2 + 0.25), h + 0.6), (0.3, 0.3, 0.4), white, e, base=True)
