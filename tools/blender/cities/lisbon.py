"""Lisbon: Belém Tower in the Tagus, the yellow tram 28, azulejo-tiled
houses with terracotta roofs.

Proportions from memory of published figures, not verified this session:
Manueline fortress (1519), ~30 m; a hexagonal bastion with domed
sentry turrets and shield-crenellations at water level, a square
four-storey tower with a loggia, balconies and a crenellated top with
turrets. Scale: 1 unit = 1.2 m."""
import math

from cities._common import lamps

CITY = {
    "id": "lisbon",
    "national_of": "PT",
    "title": "Belém Tower",
    "places": ["lisbon-pt"],
    "lat": 38.6916,
    "lon": -9.2160,
    "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 1.2
AZULEJO = ["#3C6FB0", "#E9D9A8", "#E8B9A0", "#F1E7D2", "#9CC3C9", "#F0CF9A"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    lioz = kit.mat("lioz_limestone", "#EDE5D2", 0.75)
    shade = kit.mat("lioz_shade", "#D6CCB4", 0.8)
    kit.set_walls(AZULEJO)
    kit.diorama(52)
    kit.water(0, -13.0, 52, 26)             # the Tagus
    kit.box("riverbank", (0, 13.5, 0), (52, 25, 0.06), M.plaza, base=True)
    kit.box("quay", (0, 0.6, 0), (52, 1.0, 0.6), M.stone, base=True)
    kit.box("causeway", (-1.0, -2.0, 0), (2.0, 5.0, 0.6), lioz, base=True)
    belem(kit, -1.0, -10.0, lioz, shade)
    # houses on the bank with terracotta roofs, the tram line in front of them
    x = -25.5
    while x < 25:
        w = rnd.uniform(3.8, 5.0)
        kit.roofed(x + w / 2, 19.0, w - 0.2, 6.0, rnd.uniform(7, 10), "hip", roof_h=1.4, roof_mat=M.terracotta)
        x += w
    kit.box("tram_road", (0, 11.0, 0.06), (52, 4.0, 0.04), M.road, base=True)
    tram = kit.vehicle(-6.0, 11.0, 0, "#F2C200", "tram")
    tram.scale = (0.62, 1.0, 1.0)           # the short Remodelado trams
    for x in (-20, -14, -8, 8, 14, 20):
        kit.palm(x, 5.0, 0.8)
    lamps(kit, ((-16, 2.0), (-4, 2.0), (8, 2.0), (20, 2.0)), height=4.0)
    for sx in (-1, 1):
        kit.floodlight((-1 + sx * 8, -4, 0.6), (-1, -10, 10), energy=13000, cone_deg=50)
    kit.boat(12, -16, 0.4, 7.0, "#F4F1E6")
    kit.boat(-16, -20, -0.2, 5.5, "#2E62B5", cabin=False)


def belem(kit, x, y, stone, shade):
    e = kit.empty("Belem", (x, y, 0))
    # bastion: a hexagonal-prowed platform facing the river (-Y)
    pts = [(-6.0, 4.0), (-6.0, -2.0), (-3.6, -6.0), (3.6, -6.0), (6.0, -2.0), (6.0, 4.0)]
    kit.prism("bastion", pts, 5.0, stone, parent=e)
    kit.prism("bastion_band", [(px * 1.02, py * 1.02) for px, py in pts], 0.3, shade, z=3.0, parent=e)
    for a, b in zip(pts, pts[1:]):  # shield-shaped merlons along the bastion top
        n = max(2, int(math.dist(a, b) / 1.1))
        for k in range(n):
            t = (k + 0.5) / n
            mx, my = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            kit.box("merlon", (mx, my, 5.0), (0.45, 0.45, 0.6), stone, e, base=True)
            kit.ico("cross_ball", (mx, my, 5.8), 0.2, shade, e)
    for k in range(6):  # gun ports
        kit.box("gunport", (-4.8 + k * 1.9, -6.02, 1.2), (0.7, 0.1, 0.7), kit.M.dark, e, base=True)
    for (tx, ty) in [(-6.0, -2.0), (6.0, -2.0), (-3.6, -6.0), (3.6, -6.0)]:  # domed sentry turrets
        kit.cyl("turret", (tx, ty, 5.0 + 1.0), 0.6, 2.0, stone, 10, e)
        kit.dome("turret_dome", (tx, ty, 7.0), 0.65, shade, h=0.9, segs=12, parent=e)
    # the tower
    tw, td = 12 * S * 0.75, 12 * S * 0.75
    th = 30 * S * 0.8
    kit.box("tower", (0, 2.5, 0), (tw, td, th), stone, e, base=True)
    for z in (th * 0.35, th * 0.6, th * 0.82):
        kit.box("tower_band", (0, 2.5, z), (tw + 0.25, td + 0.25, 0.3), shade, e, base=True)
    # loggia with Venetian arches facing the river, balconies above
    kit.box("loggia", (0, 2.5 - td / 2 - 0.8, th * 0.5), (tw * 0.8, 1.6, 0.3), shade, e, base=True)
    for k in range(5):
        kit.cyl("loggia_col", (-tw * 0.36 + k * tw * 0.18, 2.5 - td / 2 - 1.4, th * 0.5 + 1.3), 0.12, 2.4, stone, 8, e)
        if k < 4:
            kit.arch("loggia_arch", (-tw * 0.27 + k * tw * 0.18, 2.5 - td / 2 - 1.4, th * 0.5 + 2.4), tw * 0.15, 0.15,
                     0.2, stone, e, segs=8)
    kit.box("loggia_roof", (0, 2.5 - td / 2 - 0.8, th * 0.5 + 3.2), (tw * 0.8, 1.6, 0.3), shade, e, base=True)
    for z in (th * 0.7, th * 0.88):
        kit.opening("window", (0, 2.5 - td / 2 + 0.25, z - 1.0), 1.2, 2.0, 0.35, kit.M.dark, e)
    kit.box("top_cornice", (0, 2.5, th), (tw + 0.5, td + 0.5, 0.4), shade, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (tw / 2), 2.5 + sy * (td / 2)
            kit.cyl("top_turret", (cx, cy, th + 1.2), 0.55, 1.8, stone, 10, e)
            kit.dome("top_turret_dome", (cx, cy, th + 2.1), 0.6, shade, h=0.9, segs=12, parent=e)
    for k in range(6):
        for side in (-1, 1):
            kit.box("top_merlon", (-tw / 2 + 1.0 + k * (tw - 2) / 5, 2.5 + side * td / 2, th + 0.4), (0.4, 0.35, 0.6),
                    stone, e, base=True)
    kit.box("terrace_top", (0, 2.5, th + 0.4), (tw * 0.55, td * 0.55, 1.6), stone, e, base=True)
