"""Kuwait City: the Kuwait Towers (1979) on the shore of the Gulf.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
three slender white needle towers; the tallest (published 187 m) carries
a large sphere about halfway up and a smaller one above it; the second
(147 m) carries one sphere; the third is a plain needle. The spheres are
clad in blue, green and grey enamel discs (read here as a deep blue with
pale bands). Water and a promenade around the base. 1 unit = 4 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "kuwait_city",
    "national_of": "KW",
    "title": "Kuwait Towers",
    "places": ["kuwait-city-kw"],
    "lat": 29.3897, "lon": 48.0033, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 20),
}


def sphere(kit, name, c, r, mat, squash=1.0):
    prof = [(r * math.cos(a), r * squash * math.sin(a)) for a in [math.radians(-90 + 15 * i) for i in range(13)]]
    prof[0], prof[-1] = (0, -r * squash), (0, r * squash)
    return kit.lathe(name, prof, mat, 28, c)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("kuwait_white", "#F1F0EC", 0.45)
    blue = kit.mat("kuwait_enamel", "#2F5F8A", 0.25)
    band = kit.mat("kuwait_band", "#C7D3DE", 0.35)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    gulf = kit.mat("arabian_gulf", "#3C86A8", 0.1)
    kit.box("gulf", (0, 15.0, 0.07), (52, 22, 0.06), gulf, base=True)
    kit.box("promenade", (0, -6.0, 0), (44, 18, 0.12), kit.mat("kuwait_promenade", "#D9C7A6"), base=True)
    kit.cyl("tower_podium", (2.0, 2.0, 0.3), 9.0, 0.6, kit.mat("kuwait_podium", "#E7DDCB"), 32)

    # the main tower: a tapering needle with two spheres
    x, y = 4.5, 2.5
    kit.cyl("main_shaft", (x, y, 0.6 + 23.0), 1.1, 46.0, white, 16, r2=0.35)
    sphere(kit, "main_sphere", (x, y, 21.0), 4.4, blue)
    kit.cyl("main_band", (x, y, 21.0), 4.45, 0.5, band, 28)
    kit.cyl("restaurant_glass", (x, y, 22.6), 4.0, 0.9, M.window_glow, 28)
    sphere(kit, "upper_sphere", (x, y, 31.0), 2.6, blue)
    kit.cyl("upper_band", (x, y, 31.0), 2.65, 0.4, band, 24)
    kit.cyl("main_needle", (x, y, 47.0 + 3.0), 0.3, 6.0, white, 8, r2=0.0)
    # the second tower with one sphere
    x2, y2 = -2.5, 4.0
    kit.cyl("second_shaft", (x2, y2, 0.6 + 18.5), 0.9, 37.0, white, 16, r2=0.25)
    sphere(kit, "second_sphere", (x2, y2, 18.0), 3.6, blue)
    kit.cyl("second_band", (x2, y2, 18.0), 3.65, 0.45, band, 28)
    kit.cyl("second_needle", (x2, y2, 37.6 + 2.0), 0.22, 4.0, white, 8, r2=0.0)
    # the third, a plain needle
    x3, y3 = 0.5, -2.5
    kit.cyl("third_shaft", (x3, y3, 0.6 + 14.0), 0.7, 28.0, white, 16, r2=0.12)
    kit.cyl("third_needle", (x3, y3, 28.6 + 1.0), 0.12, 2.0, white, 8, r2=0.0)
    wash(kit, (2.0, 2.0, 0.6), 36.0, 6.0, energy=0.3)

    for x in range(-22, 23, 5):
        kit.palm(x, -14.5, 0.75)
    for x in (-20, -14, 16, 21):
        kit.palm(x, 1.5, 0.7)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-12, 3), (14, 3)))
    traffic(kit, [(-14, 0, "#F4F1E6"), (2, 1, "#2A2D33"), (15, 0, "#C9A227")])
