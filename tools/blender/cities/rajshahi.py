"""Rajshahi: Varendra Research Museum (1910), the oldest museum in
Bangladesh, seen into its garden courtyard.

Checked against Wikimedia Commons photos (4 Dec 2026), which show the
courtyard: white arcades of cusped (multifoil) arches on square piers,
ochre arch recesses, carved stone sculptures on plinths in a lawn. The
street facade was NOT checked (no usable photo), so the scene looks into
the courtyard from a corner: the near wing is cut away to show the
arcades. Added from common knowledge: the Padma's riverside plantings.
1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "rajshahi",
    "title": "Varendra Research Museum",
    "places": ["rajshahi-bd"],
    "lat": 24.3683, "lon": 88.5925, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 88,
    "target": (2.5, 0, 9),
}


def arcade(kit, parent, length, h, n, white, ochre):
    """A run of cusped arches on square piers, facing -Y."""
    span = length / n
    for k in range(n + 1):
        x = -length / 2 + k * span
        kit.box("pier", (x, 0, 0), (0.9, 0.9, h), white, parent, base=True)
        kit.box("pier_cap", (x, 0, h - 0.35), (1.1, 1.1, 0.35), white, parent, base=True)
    for k in range(n):
        x = -length / 2 + (k + 0.5) * span
        kit.arch("cusp_arch", (x, 0, h - 1.4), span - 0.9, 0.35, 0.8, white, parent, segs=10)
        for c in (-1, 0, 1):  # the cusps: three small lobes along the arch
            a = math.pi / 2 + c * 0.9
            r = (span - 0.9) / 2
            kit.ico("cusp", (x + math.cos(a) * r * 0.92, 0, h - 1.4 + math.sin(a) * r * 0.92), 0.28, white, parent)
        kit.box("recess", (x, 0.6, 0), (span - 0.9, 0.2, h - 0.6), ochre, parent, base=True)
    kit.box("entablature", (0, 0, h), (length + 1.0, 1.4, 0.9), white, parent, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("vrm_white", "#F4F1E8", 0.7)
    ochre = kit.mat("vrm_ochre", "#E2B77A", 0.8)
    red = kit.mat("vrm_red", "#B5543A", 0.85)
    stone = kit.mat("sculpture_stone", "#3A3B40", 0.6)
    kit.diorama(52)
    kit.box("lawn", (0, -2, 0.0), (30, 26, 0.08), M.grass, base=True)
    kit.box("walk", (0, -2, 0.08), (30, 2.0, 0.05), M.plaza, base=True)
    kit.box("walk_y", (0, -2, 0.08), (2.0, 26, 0.05), M.plaza, base=True)
    h = 6.0
    # back wing (north) and left wing (west): two storeys, arcade below
    for name, loc, rot, L in [("north", (0, 14.0, 0), 0.0, 36.0), ("west", (-16.0, -2.0, 0), -math.pi / 2, 28.0)]:
        w = kit.empty(name, loc, (0, 0, rot))
        kit.box("wing", (0, 3.4, 0), (L, 6.0, h * 2), white, w, base=True)
        kit.box("roof_band", (0, 3.4, h * 2), (L + 0.6, 6.6, 0.6), red, w, base=True)
        kit.box("parapet", (0, 0.6, h * 2 + 0.6), (L, 0.4, 0.8), white, w, base=True)
        arcade(kit, w, L - 2, h, 8 if L > 30 else 6, white, ochre)
        for k in range(8 if L > 30 else 6):
            x = -(L - 2) / 2 + (k + 0.5) * (L - 2) / (8 if L > 30 else 6)
            kit.opening("upper_win", (x, 0.35, h + 1.4), 1.4, 2.8, 0.3, M.window_glow, w, pointed=False)
    # a low corner tower with a small dome where the wings meet
    kit.box("corner", (-16.0, 14.0, 0), (6.5, 6.5, h * 2 + 1.4), white, base=True)
    kit.cyl("corner_drum", (-16.0, 14.0, h * 2 + 2.0), 2.2, 1.2, white, 16)
    kit.dome("corner_dome", (-16.0, 14.0, h * 2 + 2.6), 2.3, red, h=2.4, segs=16)
    # sculptures on plinths in the courtyard
    for x, y in [(-6, -10), (6, -10), (-6, 4), (6, 4), (0, -15)]:
        kit.box("plinth", (x, y, 0.08), (1.2, 1.2, 1.4), white, base=True)
        kit.prism("stele", [(-0.45, -0.15), (0.45, -0.15), (0.45, 0.15), (-0.45, 0.15)], 2.0, stone,
                  loc=(x, y, 1.48), top_scale=0.7)
        kit.ico("stele_top", (x, y, 3.5), 0.38, stone, squash=1.3)
    for x, y in [(12, -18), (20, -10), (20, 6), (12, -6), (22, 20), (-24, -22)]:
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    for x in (-10, 10):
        kit.palm(x, -20, 0.85)
    lamps(kit, ((-3, -14), (3, -14), (-3, 8), (3, 8)), height=3.5)
    wash(kit, (-6, 8, 0), 12, 18, energy=1.0)
