"""Willemstad: the Handelskade.

Drawn from general knowledge of published photos, shapes and colours
only: the row of 18th-century Dutch colonial merchant houses along the
Punda waterfront of St. Anna Bay, each painted a bright colour (yellow,
coral, blue, mint, orange, red) with white trim, curved and stepped
gables facing the water, red tile roofs; the quay with its cafe
umbrellas; the Queen Emma pontoon bridge across the bay, strung with
arches of lights. 1 unit = 1.5 m."""
import math

CITY = {
    "id": "willemstad",
    "national_of": "CW",
    "title": "Handelskade",
    "places": ["willemstad-cw"],
    "lat": 12.1060, "lon": -68.9335, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 2, 7),
}


def dutch_house(kit, x, y, w, d, h, wall, white, roof, gable_kind):
    kit.box("house", (x, y + d / 2, 0.06), (w, d, h), wall, base=True)
    g = w * 0.55
    if gable_kind == "curved":
        pts = [(-w / 2, 0), (w / 2, 0), (w / 2, 0.25 * g), (w * 0.28, 0.45 * g), (w * 0.22, 0.8 * g),
               (0, g), (-w * 0.22, 0.8 * g), (-w * 0.28, 0.45 * g), (-w / 2, 0.25 * g)]
    else:   # stepped
        pts = [(-w / 2, 0), (w / 2, 0), (w / 2, 0.3 * g), (w * 0.32, 0.3 * g), (w * 0.32, 0.65 * g),
               (w * 0.15, 0.65 * g), (w * 0.15, g), (-w * 0.15, g), (-w * 0.15, 0.65 * g), (-w * 0.32, 0.65 * g),
               (-w * 0.32, 0.3 * g), (-w / 2, 0.3 * g)]
    holder = kit.empty("gable_holder", (x, y + 0.3, 0.06 + h))
    kit.prism("gable", pts, 0.3, wall, parent=holder, rot=(math.pi / 2, 0, 0))
    kit.gable("roof", (x, y + d / 2 + 0.15, 0.06 + h), d - 0.3, w - 0.2, g * 0.85, roof, rot=(0, 0, math.pi / 2))
    kit.box("cornice", (x, y - 0.05, 0.06 + h - 0.3), (w + 0.2, 0.3, 0.3), white, base=True)
    for row, z in enumerate((0.06 + 0.4, 0.06 + h * 0.52)):
        n = 3 if w > 5 else 2
        for k in range(n):
            wx = x - w / 2 + w / (n + 1) * (k + 1)
            kit.box("window_trim", (wx, y - 0.04, z + 0.3), (1.2, 0.08, 2.0 if row else 2.6), white, base=True)
            kit.box("window", (wx, y - 0.08, z + 0.45), (0.8, 0.08, 1.6 if row else 2.2),
                    kit.M.window_glow if row else kit.M.dark, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("trim_white", "#F6F3EC", 0.6)
    roof = kit.mat("dutch_roof", "#B8502F", 0.8)
    bay = kit.mat("st_anna_bay", "#2E8FB0", 0.12)
    kit.diorama(52)
    kit.box("bay", (0, -16.0, 0), (52, 20.0, 0.07), bay, base=True)
    kit.box("quay", (0, -4.0, 0), (52, 4.0, 0.5), kit.mat("quay", "#CFC7B6", 0.9), base=True)
    kit.box("quay_edge", (0, -6.1, 0), (52, 0.3, 0.6), M.stone, base=True)

    colours = ["#F2C230", "#E8735A", "#5DA9D6", "#8FD1B5", "#F09A3E", "#D9473F", "#F2E07A", "#6FB3A0"]
    x = -24.5
    k = 0
    while x < 23.5:
        w = rnd.uniform(4.8, 6.4)
        wall = kit.mat(f"handelskade_{k % len(colours)}", colours[k % len(colours)], 0.75)
        dutch_house(kit, x + w / 2, -2.0, w - 0.15, 7.0, rnd.uniform(7.0, 9.5), wall, white, roof,
                    "curved" if k % 3 != 1 else "stepped")
        x += w
        k += 1
    # cafe umbrellas on the quay
    for ux in (-18.0, -10.0, -2.0, 6.0, 14.0):
        kit.cyl("umbrella_pole", (ux, -4.6, 0.5 + 1.1), 0.06, 2.2, M.pole, 6)
        kit.cyl("umbrella", (ux, -4.6, 2.7), 1.3, 0.5, kit.mat("umbrella", "#F4F1E6", 0.7), 10, r2=0.1)
    # a second row of houses and a church tower behind
    kit.set_walls(["#F3E7C6", "#EBC0B5", "#C9D3E0", "#F1DFA0"])
    for bx in (-18.0, -6.0, 6.0, 18.0):
        kit.roofed(bx, 14.0, 9.0, 8.0, rnd.uniform(9.0, 12.0), roof="gable", roof_h=2.4, roof_mat=roof)
    kit.box("church_tower", (-12.0, 20.0, 0.0), (3.0, 3.0, 16.0), white, base=True)
    kit.cyl("church_spire", (-12.0, 20.0, 16.0 + 2.0), 2.0, 4.0, roof, 4, r2=0.0, rot=(0, 0, math.pi / 4))

    # the Queen Emma pontoon bridge across the bay, its arches of lights
    bx0 = 16.0
    for k in range(9):
        y = -7.0 - k * 2.2
        kit.box("pontoon", (bx0, y, 0.0), (3.6, 1.8, 0.5), kit.mat("pontoon", "#5A6470", 0.6), base=True)
    kit.box("bridge_deck", (bx0, -16.0, 0.5), (3.0, 20.0, 0.2), kit.mat("bridge_deck", "#8C8478", 0.8), base=True)
    for k in range(5):
        y = -8.0 - k * 4.4
        kit.arch("light_arch", (bx0, y, 0.7), 3.0, 0.12, 0.12,
                 kit.mat("bridge_lights", "#F2E8C8", 0.4, "#FFD58A", 6.0, night=True), rot=(0, 0, 0), segs=10)
    for (x, y) in ((-22, -4.6), (22, -4.6)):
        kit.palm(x, y, 0.9)
    for x in (-14.0, -6.0, 2.0, 10.0):
        kit.lamp(x, -5.2, 4.5)
    for (x, y, yaw) in ((-14.0, -14.0, 0.2), (2.0, -18.0, -0.3)):
        kit.boat(x, y, yaw, 7.0, "#F2F0EA")
