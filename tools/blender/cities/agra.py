"""Agra: the Taj Mahal on its marble plinth by the Yamuna, the char-bagh
garden with its long water channel and cypress rows, the red sandstone
mosque and jawab on either side.

Proportions from memory of published figures, not verified this session:
plinth ~95 m square and ~7 m high; the mausoleum a ~55 m chamfered cube
with a ~33 m pointed iwan on each face and two tiers of niches beside it;
an onion dome on a tall drum, ~73 m to the finial; four chhatris round the
dome; four 40 m minarets at the plinth corners. Scale: 1 unit = 2.4 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "agra",
    "title": "Taj Mahal",
    "places": ["agra-in"],
    "lat": 27.1751,
    "lon": 78.0421,
    "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 2.4


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("makrana_white", "#F5F2EB", 0.55)
    inlay = kit.mat("pietra_dura", "#D8D1C2", 0.6)
    red = kit.mat("taj_red_sandstone", "#A9503A", 0.8)
    path = kit.mat("garden_path", "#D9C3A3")

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.water(0, 24.0, 52, 4.0)            # the Yamuna behind
    # char-bagh: lawns, cross paths and the central water channel
    kit.box("garden_paths", (0, -12.0, 0), (34, 12, 0.06), path, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("lawn", (sx * 8.8, -12.0 + sy * 3.1, 0.06), (14.6, 5.0, 0.08), M.grass, base=True)
    kit.box("channel_edge", (0, -12.0, 0.06), (2.6, 12, 0.1), marble, base=True)
    kit.box("channel", (0, -12.0, 0.12), (1.6, 11.6, 0.06), M.water, base=True)
    kit.box("tank_edge", (0, -12.0, 0.06), (4.6, 4.6, 0.3), marble, base=True)
    kit.box("tank", (0, -12.0, 0.2), (3.8, 3.8, 0.14), M.water, base=True)
    for k in range(6):
        kit.cyl("fountain", (0, -17.0 + k * 2.0, 0.5), 0.07, 0.8, kit.mat("jet", "#F4F8FF", 0.2), 6)
    for x in (-15.5, -2.2, 2.2, 15.5):
        for y in range(-17, -6, 3):
            kit.conifer(x, y, 0.62)

    taj(kit, 0.0, 10.0, marble, inlay)
    wash(kit, (0.0, 10.0, 2.2), 24.0, 12.0)
    for sx in (-1, 1):
        mosque(kit, sx * 22.0, 10.0, red, marble)

    lamps(kit, ((-18, -18.5), (18, -18.5), (-18, -5), (18, -5)), height=4.0)
    for sx in (-1, 1):
        kit.floodlight((sx * 10, -6, 0.5), (0, 10.0, 12), energy=15000, cone_deg=55)
    traffic(kit, [(-14, 0, "#E8E4DA"), (-3, 1, "#2E8B45", "taxi", {"roof": "#F2C230"}), (11, 0, "#B8322B", "bus")])


def taj(kit, x, y, marble, inlay):
    e = kit.empty("TajMahal", (x, y, 0), scale=0.78)  # tile fit: effective 1 unit = 3.1 m
    P = 95 * S / 2
    ph = 6.7 * S
    kit.box("plinth", (0, 0, 0), (2 * P, 2 * P, ph), marble, e, base=True)
    for fy in (-1, 1):  # arcaded niches round the plinth
        for k in range(-9, 10):
            kit.box("plinth_niche", (k * 2.0, fy * (P + 0.02), 0.35), (1.1, 0.1, ph - 0.8), inlay, e, base=True)
    kit.box("plinth_stair", (0, -P - 1.2, 0), (5.0, 2.4, ph * 0.5), marble, e, base=True)

    # the chamfered cube: an octagon with long faces and short corner faces
    H = 33 * S + 0.6
    a, c = 55 * S / 2, 55 * S / 2 * 0.78   # small chamfers, wide main faces
    shadow = kit.mat("niche_shadow", "#77726A", 0.85)
    oct_pts = [(-c, -a), (c, -a), (a, -c), (a, c), (c, a), (-c, a), (-a, c), (-a, -c)]
    kit.prism("body", oct_pts, H, marble, z=ph, parent=e)
    kit.prism("parapet", oct_pts, 0.5, inlay, z=ph + H, parent=e, top_scale=1.0)
    for f in range(4):
        face = kit.empty("face", (0, 0, ph), (0, 0, f * math.pi / 2), e)
        # the great iwan: a pointed arch in a rectangular frame (pishtaq)
        kit.box("pishtaq", (0, -a - 0.12, 0), (2 * c * 0.6, 0.3, H + 1.6), marble, face, base=True)
        kit.box("pishtaq_frame", (0, -a - 0.28, 0.4), (2 * c * 0.54, 0.08, H + 0.4), inlay, face, base=True)
        kit.opening("iwan", (0, -a - 0.05, 0.2), 2 * c * 0.36, H - 1.6, 0.3, shadow, face)
        kit.box("iwan_grille", (0, -a - 0.32, 0.2), (2 * c * 0.22, 0.06, (H - 1.6) * 0.38), inlay, face, base=True)
        # two tiers of smaller pointed niches either side of the iwan
        for sx in (-1, 1):
            for tier in (0, 1):
                kit.opening("niche", (sx * c * 0.8, -a + 0.1, 0.6 + tier * H * 0.48),
                            c * 0.3, H * 0.4, 0.25, shadow, face)
        # the chamfered corner face also carries two niches
        corner = kit.empty("corner", (0, 0, 0), (0, 0, math.pi / 4), face)
        r = (a + c) / 2 * math.sqrt(2) * 0.995
        for tier in (0, 1):
            kit.opening("corner_niche", (0, -r + 0.1, 0.6 + tier * H * 0.48), (a - c) * 0.85, H * 0.4, 0.25,
                        shadow, corner)
    # guldasta pinnacles at the eight corners
    for (px, py) in oct_pts:
        kit.cyl("guldasta", (px, py, ph + H + 1.4), 0.28, 2.8, marble, 8, e, r2=0.1)
    z = ph + H + 0.5
    # four chhatris around the drum
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * a * 0.55, sy * a * 0.55
            for k in range(8):
                t = 2 * math.pi * k / 8
                kit.cyl("chhatri_col", (cx + math.cos(t) * 1.3, cy + math.sin(t) * 1.3, z + 1.3), 0.12, 2.6, marble, 6, e)
            kit.cyl("chhatri_slab", (cx, cy, z + 2.75), 1.75, 0.3, marble, 12, e)
            kit.onion("chhatri_dome", (cx, cy, z + 2.9), 1.45, 2.6, marble, 16, e)
            kit.cyl("chhatri_finial", (cx, cy, z + 5.8), 0.07, 0.9, kit.M.gold, 6, e)
    # drum, the great onion dome, lotus crown and finial
    kit.cyl("drum", (0, 0, z + 1.4), 4.5, 2.8, marble, 32, e)
    kit.cyl("drum_band", (0, 0, z + 2.6), 4.6, 0.3, inlay, 32, e)
    zd = z + 2.8
    prof = [(4.3, zd), (4.9, zd + 1.2), (5.25, zd + 2.6), (5.2, zd + 3.8), (4.8, zd + 5.0), (4.0, zd + 6.2),
            (2.9, zd + 7.4), (1.8, zd + 8.4), (0.9, zd + 9.3), (0.35, zd + 9.9), (0, zd + 10.1)]
    kit.lathe("dome", prof, marble, 40, (0, 0, 0), e)
    kit.lathe("lotus", [(1.9, zd + 8.15), (1.5, zd + 8.6)], inlay, 24, (0, 0, 0), e, caps=False)
    kit.cyl("finial", (0, 0, zd + 11.4), 0.12, 2.8, kit.M.gold, 8, e)
    for k, rr in enumerate((0.32, 0.26, 0.2)):
        kit.ico("finial_ball", (0, 0, zd + 10.5 + k * 0.6), rr, kit.M.gold, e)
    # minarets at the plinth corners
    for sx in (-1, 1):
        for sy in (-1, 1):
            mx, my = sx * (P - 1.3), sy * (P - 1.3)
            mh = 40 * S
            kit.cyl("minaret", (mx, my, ph + mh / 2), 1.05, mh, marble, 16, e, r2=0.85)
            for bz in (0.34, 0.66, 0.92):
                kit.cyl("balcony", (mx, my, ph + mh * bz), 1.5 - bz * 0.35, 0.35, inlay, 16, e)
            for k in range(8):
                t = 2 * math.pi * k / 8
                kit.cyl("m_col", (mx + math.cos(t) * 0.8, my + math.sin(t) * 0.8, ph + mh + 0.6), 0.07, 1.2, marble, 6, e)
            kit.cyl("m_slab", (mx, my, ph + mh + 1.25), 1.1, 0.2, marble, 12, e)
            kit.onion("m_dome", (mx, my, ph + mh + 1.35), 0.9, 1.6, marble, 12, e)


def mosque(kit, x, y, red, marble):
    """The red sandstone mosque (west) / jawab (east) flanking the tomb."""
    e = kit.empty("mosque", (x, y, 0))
    kit.box("base", (0, 0, 0), (7.5, 14, 1.2), red, e, base=True)
    kit.box("hall", (0, 0, 1.2), (6, 13, 5.5), red, e, base=True)
    side = 1 if x < 0 else -1  # faces the tomb
    f = kit.empty("hall_face", (side * 3.02, 0, 1.2), (0, 0, side * -math.pi / 2), e)
    for k in (-1, 0, 1):
        kit.opening("arch", (k * 4.0, 0.3, 0), 2.4 if k else 3.2, 4.0 if k else 4.8, 0.4, kit.M.dark, f)
    for k in (-1, 0, 1):
        kit.cyl("drum", (0, k * 4.0, 7.0), 1.3, 0.6, red, 16, e)
        kit.onion("dome", (0, k * 4.0, 7.3), 1.5 if k else 1.9, 2.8 if k else 3.4, marble, 16, e)
    for sy in (-1, 1):
        kit.cyl("corner_tower", (side * 2.5, sy * 6.2, 4.5), 0.6, 9.0, red, 8, e)
        kit.onion("corner_cap", (side * 2.5, sy * 6.2, 9.0), 0.6, 1.1, marble, 10, e)
