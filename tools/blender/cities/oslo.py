"""Oslo: the Opera House at Bjorvika (2008).

Reference: Wikipedia (Oslo Opera House; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: white stone
roof planes that slope straight down into the fjord so people can walk
up onto the roof, a tall glass foyer under the roof edge, and a pale
aluminium-clad fly tower rising from the flat top; the slim mixed
towers of the Barcode row behind. 1 unit = 1.5 m."""
import math

from cities._common import lamps

CITY = {
    "id": "oslo",
    "national_of": "NO",
    "title": "Oslo Opera House",
    "places": ["oslo-no"],
    "lat": 59.9075, "lon": 10.7531, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 8),
}


def wedge(kit, name, x0, x1, y0, y1, h, mat):
    """Ramp across X from x0 to x1: z = 0 at y0 rising to h at y1."""
    v = [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0), (x0, y1, h), (x1, y1, h)]
    f = [[0, 3, 2, 1], [0, 1, 5, 4], [3, 4, 5, 2], [0, 4, 3], [1, 2, 5]]
    return kit.mesh(name, v, f, mat)


def build(kit):
    M = kit.M
    marble = kit.mat("opera_marble", "#F1F0EB", 0.55)
    alu = kit.mat("opera_alu", "#DDE1E2", 0.35)
    kit.diorama(52)
    # the fjord fills the front of the tile
    kit.box("fjord", (0, -15.5, 0.0), (52, 21, 0.1), M.water, base=True)
    kit.box("quay_edge", (14, -5.2, 0.0), (24, 0.6, 0.5), M.stone, base=True)
    # the roof slopes down into the water
    wedge(kit, "roof_ramp", -16, 2.6, -12.0, 3.0, 8.0, marble)
    kit.box("roof_top", (-1, 8.5, 0), (30, 11, 8.0), marble, base=True)
    kit.box("roof_side", (17.0, 8.5, 0), (6, 11, 5.4), marble, base=True)
    # the glass foyer under the overhanging roof edge
    kit.box("foyer_glass", (7.0, -0.5, 0), (9.6, 7.2, 7.8), M.window_glow, base=True)
    kit.box("foyer_roof", (7.5, -0.8, 7.75), (11.8, 8.6, 0.6), marble, base=True)
    for i in range(6):
        kit.box("foyer_fin", (2.6 + i * 1.75, -4.18, 0), (0.18, 0.3, 7.78), alu, base=True)
    # the fly tower
    kit.box("fly_tower", (0, 10.5, 7.9), (11, 8, 9.2), alu, base=True)
    for r in range(6):
        kit.box("fly_tower_seam", (0, 6.45, 9.0 + r * 1.4), (11.1, 0.12, 0.12), kit.mat("seam", "#BFC5C7", 0.4),
                base=True)
    # people walking up the roof
    for x, y in ((-10, -6), (-4, -3), (1, -7), (-7, 0), (3, -1)):
        z = (y + 12.0) / 15.0 * 8.0
        kit.cyl("walker", (x, y, z + 0.6), 0.25, 1.2, kit.mat("coat", "#2B2F3A", 0.7), 6)
    # the Barcode towers behind
    rnd = kit.rnd
    x = -25.0
    for w, h in ((5, 22), (4, 30), (6, 18), (4, 27), (5, 34), (4, 21), (6, 25)):
        col = rnd.choice(["#3B4552", "#D8D2C6", "#5D6E7E", "#E9E6DE"])
        kit.box("barcode", (x + w / 2, 21.5, 0), (w - 0.8, 7, h), kit.building_mat(f"barcode_{col}", col), base=True)
        x += w + 1.6
    kit.boat(-12, -20, 0.2, 7.0)
    kit.boat(14, -15, 2.9, 5.0, "#C9372C")
    lamps(kit, ((12, -3.5), (20, -3.5), (16, 3)))
