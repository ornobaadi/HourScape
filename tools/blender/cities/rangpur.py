"""Rangpur: Tajhat Palace (Tajhat Zamindar Bari), early 20th century.

Checked against a Wikipedia photo (4 Dec 2026): a white two-storey palace,
long symmetrical front with round-arched windows, a grand central marble
staircase rising to the first floor, a central square tower topped by a
ribbed dome with a lantern, corner pavilions with small domes and rooftop
balustrades, a formal garden with a fountain in front. Proportions
estimated from the photo (published front ~76 m), scaled to fit.
1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "rangpur",
    "title": "Tajhat Palace",
    "places": ["rangpur-bd"],
    "lat": 25.7439, "lon": 89.2752, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (2.5, 0, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("tajhat_white", "#F6F4EE", 0.6)
    shade = kit.mat("tajhat_shade", "#DCD9D0", 0.7)
    kit.diorama(52)
    kit.box("forecourt", (0, -6, 0), (36, 12, 0.07), M.plaza, base=True)
    p = kit.empty("Tajhat", (0, 8.0, 0))
    W, D, H = 40, 10, 11
    kit.box("body", (0, 0, 0), (W, D, H), white, p, base=True)
    kit.box("floor_band", (0, 0, H * 0.48), (W + 0.3, D + 0.3, 0.4), shade, p, base=True)
    kit.box("cornice", (0, 0, H), (W + 0.5, D + 0.5, 0.5), shade, p, base=True)
    for k in range(20):  # balustrade
        kit.box("baluster", (-W / 2 + 1 + k * (W - 2) / 19, -D / 2, H + 0.5), (0.3, 0.3, 0.9), white, p, base=True)
    kit.box("rail", (0, -D / 2, H + 1.4), (W, 0.4, 0.25), white, p, base=True)
    for row, z in enumerate((1.0, H * 0.55)):  # round-arched windows, two storeys
        for k in range(14):
            x = -W / 2 + 2 + k * (W - 4) / 13
            if abs(x) < 4.5 and row == 0:
                continue
            kit.opening("win", (x, -D / 2 + 0.15, z), 1.3, 2.6, 0.35, M.window_glow, p, pointed=False)
    # central tower with ribbed dome and lantern
    kit.box("tower", (0, -1.0, H), (7, 7, 5.0), white, p, base=True)
    for sx in (-1, 1):
        kit.opening("tower_win", (sx * 1.5, -4.55, H + 1.2), 1.2, 2.6, 0.3, M.window_glow, p, pointed=False)
    kit.cyl("drum", (0, -1.0, H + 5.6), 3.0, 1.2, shade, 24, p)
    kit.dome("dome", (0, -1.0, H + 6.2), 3.1, white, h=3.6, segs=24, parent=p)
    for k in range(12):  # ribs
        a = 2 * math.pi * k / 12
        kit.beam("rib", (math.cos(a) * 3.1, -1.0 + math.sin(a) * 3.1, H + 6.2), (0, -1.0, H + 9.8), 0.18, shade, p)
    kit.cyl("lantern", (0, -1.0, H + 10.3), 0.6, 1.0, white, 12, p)
    kit.dome("lantern_cap", (0, -1.0, H + 10.8), 0.65, shade, h=0.8, segs=12, parent=p)
    for sx in (-1, 1):  # corner pavilions
        cx = sx * (W / 2 - 2.5)
        kit.box("pavilion", (cx, -D / 2 + 2.5, H), (4, 4, 2.4), white, p, base=True)
        kit.dome("pav_dome", (cx, -D / 2 + 2.5, H + 2.4), 1.8, white, h=2.0, segs=16, parent=p)
    # grand staircase down the middle
    for k in range(10):
        kit.box("stair", (0, -D / 2 - 0.6 - k * 0.6, 0), (8.0 + k * 0.5, 0.6, H * 0.48 - k * (H * 0.048)), white, p,
                base=True)
    for sx in (-1, 1):
        kit.box("stair_wall", (sx * 4.6, -D / 2 - 3.0, 0), (0.5, 6.0, H * 0.45), shade, p, base=True)
    # fountain and garden
    kit.cyl("fountain_basin", (0, -12.0, 0.4), 3.2, 0.8, white, 24)
    kit.cyl("fountain_water", (0, -12.0, 0.84), 2.8, 0.1, M.water, 24)
    kit.cyl("fountain_col", (0, -12.0, 1.6), 0.3, 2.2, white, 10)
    for sx in (-1, 1):
        for k in range(3):
            kit.box("bed", (sx * 9, -15 + k * 4, 0.06), (6, 2.4, 0.5), M.leaves[k % 4], base=True)
    for x, y in [(-22, -16), (22, -16), (-22, 0), (22, 0), (-20, 18), (20, 18), (-10, 21), (10, 21)]:
        kit.palm(x, y, rnd.uniform(0.85, 1.0))
    lamps(kit, ((-6, -16), (6, -16)), height=4.0)
    # A white palace takes light easily: a soft wash, not a stadium (it was
    # blinding at night at 1.1).
    wash(kit, (0, 8, 0), 16, 20, energy=0.3)
