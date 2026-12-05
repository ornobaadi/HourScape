"""Stockholm: City Hall (Stadshuset) on Riddarfjärden, its tower with the
Three Crowns, Gamla stan rooftops across the water.

Proportions (from memory of published figures, not verified this session): National Romantic red-brick
palace around two courtyards, 1923; the 106 m tower on the south-east
corner carries a lantern with a copper-green spire and three gilded
crowns. Scale: 1 unit = 2.6 m (tower ~41 units)."""
import math

CITY = {
    "id": "stockholm",
    "national_of": "SE",
    "title": "Stockholm City Hall",
    "places": ["stockholm-se"],
    "lat": 59.3275,
    "lon": 18.0543,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 2.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("stadshus_brick", "#A9483A", 0.85)
    copper = kit.mat("stadshus_copper", "#5FA58E", 0.6)
    kit.set_walls(["#E3B44C", "#D9733C", "#E9D8B0", "#B8473A", "#F0E2C0", "#C98F5A"])

    kit.diorama(52)
    kit.water(0, -15.5, 52, 21)  # Riddarfjärden
    kit.box("quay", (0, -4.6, 0), (52, 0.8, 0.7), M.stone, base=True)
    kit.box("garden", (0, 8, 0), (52, 24, 0.06), M.plaza, base=True)

    hall(kit, -2.0, 9.0, brick, copper)
    # Gamla stan across the water: narrow coloured houses with steep roofs (front-left corner)
    kit.box("gamla_stan", (-19, -20, 0), (14, 10, 0.6), M.stone, base=True)
    x = -25.5
    while x < -12.5:
        w = rnd.uniform(2.4, 3.4)
        kit.roofed(x + w / 2, -19.5, w - 0.1, 6, rnd.uniform(6, 9), "gable", roof_h=2.4,
                   roof_mat=kit.M.terracotta, rot_z=math.pi / 2)
        x += w
    kit.cyl("church_spire", (-16, -22.5, 6), 0.9, 12, copper, 8, r2=0.05)
    for x in (-20, -14, 14, 20):
        kit.tree(x, -2.5, 0.85)
    for p in [(-12, -3.5), (8, -3.5), (16, 16), (-18, 16)]:
        kit.lamp(*p)
    kit.floodlight((8, -8, 0.6), (8.5, 3.0, 30), energy=14000, cone_deg=30)
    kit.floodlight((-10, -8, 0.6), (-2, 9, 8), energy=9000, cone_deg=60)
    kit.boat(4, -12, 0.1, 9.0, "#F4F1E6")
    kit.boat(18, -18, 2.9, 6.0, "#2E62B5")


def hall(kit, x, y, brick, copper):
    e = kit.empty("Stadshuset", (x, y, 0))
    # the palace: perimeter ranges round two courtyards, with a waterfront arcade
    for (cx, cy, w, d, h) in [(0, -6.5, 30, 5, 9.5), (0, 6.5, 30, 5, 9.5), (-12.3, 0, 4.6, 17.4, 9.4), (12.3, 0, 4.6, 17.4, 9.4),
                              (-1, 0, 4, 8, 11.0)]:
        kit.box("range", (cx, cy, 0), (w, d, h), brick, e, base=True)
        kit.gable("range_roof", (cx, cy, h), w if w > d else d, d if w > d else w, 2.2, copper, e,
                  rot=(0, 0, 0 if w > d else math.pi / 2))
    for k in range(10):
        kit.opening("arcade", (-13 + k * 2.9, -9.0 + 0.3, 0), 1.6, 3.6, 0.4, kit.M.window_glow, e, pointed=False)
    for k in range(14):
        kit.box("window", (-13.5 + k * 2.08, -9.06, 5.5), (0.7, 0.1, 1.8), kit.M.window_glow, e, base=True)
    # the tower on the south-east corner
    tx, ty = 10.5, -6.15   # tower face sits proud of the range (no coplanar faces)
    th = 80 * S
    kit.box("tower", (tx, ty, 0), (6.0, 6.0, th), brick, e, base=True)
    for f in range(4):
        face = kit.empty("tface", (tx, ty, 0), (0, 0, f * math.pi / 2), e)
        for k in (-1, 0, 1):
            kit.box("slit", (k * 1.4, -3.03, th - 9.0), (0.5, 0.1, 6.0), kit.M.dark, face, base=True)
    kit.box("gallery", (tx, ty, th), (6.8, 6.8, 0.6), kit.mat("stone_trim", "#D9D2C4", 0.8), e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("turret", (tx + sx * 3.1, ty + sy * 3.1, th + 1.6), 0.45, 2.6, copper, 8, e, r2=0.05)
    kit.cyl("lantern", (tx, ty, th + 2.6), 2.0, 4.0, brick, 8, e, r2=1.8)
    kit.lathe("lantern_roof", [(2.2, th + 4.6), (1.6, th + 6.0), (0.9, th + 9.5), (0.25, th + 12.0)], copper, 8,
              (tx, ty, 0), e)
    # the Three Crowns
    z = th + 12.0
    for dx, dy in [(0, 0.55), (-0.5, -0.3), (0.5, -0.3)]:
        kit.cyl("crown", (tx + dx, ty + dy, z + 0.35), 0.38, 0.7, kit.M.gold, 8, e, r2=0.48)
    kit.cyl("crown_spike", (tx, ty, z + 1.2), 0.08, 1.0, kit.M.gold, 6, e)
