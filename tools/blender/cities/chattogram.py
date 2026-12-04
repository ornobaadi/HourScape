"""Chattogram: the colonial Court Building on Fairy Hill (Pori Pahar), and
the port on the Karnaphuli behind it: ship-to-shore cranes over a loaded
container ship. Green CNG auto-rickshaws and a rickshaw on the street.

Checked against the Wikipedia photo this session (shape and colour only):
the Court Building (1892-98, Indo-Saracenic) is a long arcaded block in
deep terracotta red, two storeys of arched openings, with a taller
square tower carrying a small dome, round oculus windows and domed
corner turrets. The hill, the port layout and all dimensions are from
memory, not verified; the port is compressed into the back of the tile."""
import math

from cities._common import lamps, three_wheeler, wash
from cities.dhaka import rickshaw

CITY = {
    "id": "chattogram",
    "title": "Chattogram Court Building",
    "places": ["chattogram-bd"],
    "lat": 22.3348,
    "lon": 91.8348,
    "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("court_red", "#B9493F", 0.8)
    red_dark = kit.mat("court_red_dark", "#963A33", 0.8)
    cream = kit.mat("court_cream", "#E9DFCB", 0.75)
    kit.set_walls(["#E6DCC6", "#D4C3A6", "#C9D3C9", "#E2CFC0", "#BFC7C2"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # Karnaphuli along the right and back edges
    river = kit.mat("karnaphuli", "#4E7F93", 0.12)
    kit.box("river", (17.6, 5.0, 0.07), (16.8, 42, 0.06), river, base=True)
    kit.box("quay", (8.6, 5.0, 0), (3.2, 42, 0.9), kit.mat("quay_concrete", "#A7A39A"), base=True)

    # Fairy Hill: terraced green mound with a winding road
    hill = [(-24, -12), (-6, -14), (4, -9), (5, 6), (-2, 14), (-20, 15), (-25, 4)]
    kit.prism("hill_low", hill, 3.0, M.leaves[2], top_scale=0.86)
    kit.prism("hill_top", [(x * 0.84 - 1.5, y * 0.84 + 0.5) for x, y in hill], 2.0, M.leaves[0], z=3.0,
              top_scale=0.9)
    kit.beam("hill_road", (2.0, -16.5, 0.1), (-4.0, -8.0, 4.6), 2.4, M.road, d=0.3)
    for _ in range(14):
        a = rnd.uniform(0, 2 * math.pi)
        kit.tree(-9 + math.cos(a) * rnd.uniform(11, 14), 1 + math.sin(a) * rnd.uniform(9, 12), rnd.uniform(0.8, 1.1))

    court(kit, -10.5, 1.5, 5.0, red, red_dark, cream)
    wash(kit, (-10.5, 1.5, 5.0), 10.0, 12.0, energy=0.9)

    port(kit, rnd)

    lamps(kit, ((-14, -16.5), (2, -16.5), (16, -16.5), (-2, -6)))
    for x, lane, col in [(-15, 0, "#2E8B45"), (-2, 1, "#2E8B45"), (12, 0, "#2E8B45")]:
        three_wheeler(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col)
    rickshaw(kit, 4.0, -21.3, math.radians(-90), "#D8343A")
    kit.vehicle(20, -23.8, math.pi, "#E8E4DA", "bus")


def court(kit, x, y, z, red, dark, cream):
    e = kit.empty("CourtBuilding", (x, y, z))
    W, D, H = 22.0, 7.0, 6.4
    kit.box("plinth", (0, 0, 0), (W + 1.2, D + 1.2, 0.6), cream, e, base=True)
    kit.box("body", (0, 0, 0.6), (W, D, H), red, e, base=True)
    for zz in (0.6 + H / 2, 0.6 + H):
        kit.box("string_course", (0, 0, zz - 0.15), (W + 0.25, D + 0.25, 0.3), dark, e, base=True)
    kit.box("parapet", (0, 0, 0.6 + H + 0.15), (W + 0.1, D + 0.1, 0.7), red, e, base=True)
    for k in range(int(W / 1.2)):
        kit.box("merlon", (-W / 2 + 0.6 + k * 1.2, -D / 2 - 0.02, 0.6 + H + 0.85), (0.5, 0.3, 0.4), dark, e,
                base=True)
    # two storeys of arcade along the front, round-headed arches
    for row, (z0, h) in enumerate([(0.9, 2.5), (0.9 + H / 2, 2.3)]):
        for k in range(11):
            ax = -W / 2 + 1.4 + k * (W - 2.8) / 10
            if abs(ax) < 3.2:
                continue
            kit.opening("arcade", (ax, -D / 2 + 0.25, z0), 1.25, h, 0.35, kit.M.window_glow, e, pointed=False)
            kit.arch("arch_trim", (ax, -D / 2 - 0.08, z0 + h - 0.62), 1.25, 0.14, 0.16, cream, e)
    # the side elevation too (it faces the camera)
    side = kit.empty("side", (W / 2, 0, 0), (0, 0, math.pi / 2), e)
    for k in range(4):
        for z0, h in ((0.9, 2.5), (0.9 + H / 2, 2.3)):
            kit.opening("side_arch", (-D / 2 + 1.2 + k * 1.55, -0.25, z0), 1.0, h, 0.35, kit.M.window_glow, side,
                        pointed=False)
    # central tower: projecting porch, round windows, a small dome
    T = 5.2
    kit.box("tower", (0, -0.6, 0.6), (T, D + 1.2, H + 3.8), red, e, base=True)
    kit.box("tower_cornice", (0, -0.6, 0.6 + H + 3.8), (T + 0.4, D + 1.6, 0.35), dark, e, base=True)
    kit.opening("porch", (0, -D / 2 - 0.85, 0.6), 2.6, 3.6, 0.5, kit.M.dark, e, pointed=False)
    kit.arch("porch_trim", (0, -D / 2 - 1.3, 0.6 + 2.3), 2.6, 0.25, 0.2, cream, e)
    for k in (-1, 0, 1):
        kit.cyl("oculus", (k * 1.4, -D / 2 - 1.22, 0.6 + H + 1.6), 0.42, 0.12, kit.M.window_glow, 16, e,
                (math.pi / 2, 0, 0))
        kit.cyl("oculus_ring", (k * 1.4, -D / 2 - 1.2, 0.6 + H + 1.6), 0.55, 0.1, cream, 16, e, (math.pi / 2, 0, 0))
    kit.cyl("drum", (0, -0.6, 0.6 + H + 4.15 + 0.6), 1.7, 1.2, red, 16, e)
    kit.dome("dome", (0, -0.6, 0.6 + H + 5.35), 1.8, red, h=1.9, segs=20, parent=e)
    kit.cyl("finial", (0, -0.6, 0.6 + H + 7.6), 0.07, 0.9, kit.M.iron, 6, e)
    kit.cyl("flagpole", (T / 2 - 0.4, -D / 2 - 0.6, 0.6 + H + 5.4), 0.05, 3.2, kit.M.iron, 6, e)
    flag = kit.mat("bd_green", "#0B6A4A", 0.6)
    kit.box("flag", (T / 2 + 0.35, -D / 2 - 0.6, 0.6 + H + 6.4), (1.4, 0.05, 0.85), flag, e, base=True)
    kit.cyl("flag_disc", (T / 2 + 0.3, -D / 2 - 0.64, 0.6 + H + 6.82), 0.26, 0.04,
            kit.mat("bd_red", "#D3202A", 0.6), 16, e, (math.pi / 2, 0, 0))
    # domed corner turrets
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (W / 2 - 0.4), sy * (D / 2 - 0.4)
            kit.cyl("turret", (cx, cy, 0.6 + (H + 2.2) / 2), 0.75, H + 2.2, red, 8, e)
            kit.dome("turret_dome", (cx, cy, 0.6 + H + 2.2), 0.8, red, h=0.9, segs=12, parent=e)


def port(kit, rnd):
    """Two ship-to-shore cranes on the quay and a loaded container ship."""
    hull = kit.mat("ship_hull", "#2B3B55", 0.5)
    red_hull = kit.mat("ship_boot", "#9A2E2A", 0.6)
    white = kit.mat("ship_white", "#EEEDE8", 0.5)
    e = kit.empty("Ship", (19.0, 6.0, -0.2))
    L, B = 30.0, 6.4
    kit.prism("hull_lower", [(-B / 2, -L / 2), (B / 2, -L / 2), (B / 2, L / 2 - 3), (0, L / 2), (-B / 2, L / 2 - 3)],
              1.0, red_hull, parent=e)
    kit.prism("hull", [(-B / 2, -L / 2), (B / 2, -L / 2), (B / 2, L / 2 - 3), (0, L / 2), (-B / 2, L / 2 - 3)],
              2.0, hull, z=1.0, parent=e)
    kit.box("bridge", (0, -L / 2 + 2.5, 3.0), (B - 0.6, 3.6, 5.0), white, e, base=True)
    kit.box("bridge_glass", (0, -L / 2 + 4.32, 6.6), (B - 0.8, 0.08, 0.8), kit.M.window_glow, e, base=True)
    kit.box("funnel", (0, -L / 2 + 1.4, 8.0), (1.6, 1.4, 1.8), red_hull, e, base=True)
    colours = ["#B8432F", "#2F6E9E", "#3E8A52", "#D9A23A", "#7A7F86", "#E6E2D8", "#5A3F8A"]
    mats = [kit.mat(f"box_{c}", c, 0.7) for c in colours]
    for row in range(8):
        yy = -L / 2 + 6.0 + row * 2.75
        if yy > L / 2 - 4:
            break
        for col in range(3):
            for tier in range(rnd.randint(2, 4)):
                kit.box("container", (-B / 2 + 1.1 + col * 2.1, yy, 3.0 + tier * 1.05), (2.0, 2.6, 1.0),
                        rnd.choice(mats), e, base=True)
    crane_mat = kit.mat("sts_blue", "#2F6BA8", 0.5)
    for cy in (-2.0, 10.0):
        c = kit.empty("STS", (9.0, cy, 0.9))
        for lx in (-1.2, 1.2):
            for ly in (-2.0, 2.0):
                kit.beam("leg", (lx, ly, 0), (lx, ly, 11.0), 0.45, crane_mat, c)
            kit.beam("sill", (lx, -2.0, 6.0), (lx, 2.0, 6.0), 0.3, crane_mat, c)
        for ly in (-2.0, 2.0):
            kit.beam("portal", (-1.2, ly, 11.0), (1.2, ly, 11.0), 0.4, crane_mat, c)
            kit.beam("boom", (-5.0, ly * 0.5, 11.4), (17.0, ly * 0.5, 11.4), 0.45, crane_mat, c)
            kit.beam("apex_stay", (0, ly * 0.5, 16.0), (14.0, ly * 0.5, 11.6), 0.12, kit.M.iron, c)
            kit.beam("back_stay", (0, ly * 0.5, 16.0), (-5.0, ly * 0.5, 11.6), 0.12, kit.M.iron, c)
        kit.beam("apex", (0, -1.0, 11.0), (0, -1.0, 16.0), 0.35, crane_mat, c)
        kit.beam("apex2", (0, 1.0, 11.0), (0, 1.0, 16.0), 0.35, crane_mat, c)
        kit.box("cab", (6.0 + (cy + 2) * 0.3, 0, 10.0), (1.4, 1.4, 1.1), white, c, base=True)
        kit.box("machinery", (-3.6, 0, 11.6), (2.4, 2.6, 1.4), white, c, base=True)
        kit.box("spreader", (6.0 + (cy + 2) * 0.3, 0, 6.5), (1.2, 2.6, 0.3), kit.M.dark, c, base=True)
        kit.beam("hoist", (6.0 + (cy + 2) * 0.3, 0, 6.8), (6.0 + (cy + 2) * 0.3, 0, 11.2), 0.05, kit.M.iron, c)
    # stacked boxes on the quay apron
    for k in range(4):
        kit.box("yard_stack", (8.6, -15.5 + k * 2.8, 0.9), (2.0, 2.6, 1.0 * rnd.randint(1, 3)), rnd.choice(mats),
                base=True)
