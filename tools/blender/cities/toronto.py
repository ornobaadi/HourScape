"""Toronto: CN Tower beside the domed stadium, Lake Ontario in front, red
streetcar.

Proportions (from memory of published figures, not verified this session): 553.3 m. Hexagonal concrete core with
three tapering buttress wings (Y plan) up to the main pod at ~342-351 m
(the 7-storey doughnut), the small SkyPod at 447 m, then the antenna mast.
Scale: 1 unit = 8.6 m (64 units); main pod enlarged 1.3x so it reads."""
import math

CITY = {
    "id": "toronto",
    "national_of": "CA",
    "title": "CN Tower",
    "places": ["toronto-ca"],
    "lat": 43.6426,
    "lon": -79.3871,
    "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 24),
}

S = 1 / 8.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("cn_concrete", "#D8D6CF", 0.8)
    pod = kit.mat("cn_pod", "#C8CCD2", 0.5)
    kit.set_walls(["#C9D3DD", "#B6C5D2", "#D9D4CB", "#A9B8C6", "#E2DED6"])

    kit.diorama(52)
    kit.water(0, -18.5, 52, 15)  # Lake Ontario
    kit.box("waterfront", (0, -10.6, 0), (52, 1.0, 0.6), M.stone, base=True)
    kit.box("ground", (0, 7, 0), (52, 34, 0.06), M.plaza, base=True)
    kit.road(-7.4, 4.5, 52)

    cn_tower(kit, -2.0, 4.0, concrete, pod)
    stadium(kit, 14.0, 8.0)

    for x, yy, w, h in [(-21.5, 8, 6, 26), (-21, 17, 6, 20), (-13, 20, 6, 30), (-5, 21, 5.5, 18), (20, 21, 6, 24),
                        (23, 0, 5, 14)]:
        kit.building(x, yy, w, w, h, rooftop_tank=0, stair_room=0.2)
    for x in (-24, -18, -12, 6, 12, 18, 24):
        kit.tree(x, -4.0, 0.8)
    for p in [(-14, -9.5), (8, -9.5), (-10, 12), (6, 16)]:
        kit.lamp(*p)
    kit.floodlight((6, -4, 0.8), (-2, 4, 40), energy=15000, cone_deg=22)
    kit.floodlight((-10, -4, 0.8), (-2, 4, 40), energy=11000, cone_deg=22)

    kit.vehicle(-10, -6.4, 0, "#D72F26", "tram")
    kit.vehicle(10, -8.4, math.pi, "#E8E4DA", "car")
    kit.boat(-12, -19, 0.2, 7.0, "#F4F1E6")
    kit.boat(10, -22, -0.4, 5.0, "#C94A3A", cabin=False)


def cn_tower(kit, x, y, concrete, pod):
    core_r = 7.5 * S * 1.4
    # Y-plan legs: three wings that taper into the shaft
    for k in range(3):
        a = math.radians(90 + 120 * k + 15)
        L0, H = 30 * S, 335 * S
        pts = [(0, -0.9), (L0, -0.55), (L0, 0.55), (0, 0.9)]
        holder = kit.empty("wing", (x, y, 0), (0, 0, a))
        kit.prism("wing", pts, H, concrete, parent=holder, top_scale=0.25)
    hexagon = [(x + math.cos(math.radians(60 * i)) * core_r, y + math.sin(math.radians(60 * i)) * core_r)
               for i in range(6)]
    kit.prism("core", hexagon, 447 * S, concrete, top_scale=0.7)
    # main pod: the doughnut with its glass bands and the white radome ring
    z = 335 * S
    prof = [(core_r, z), (3.2, z + 0.4), (4.0, z + 1.3), (4.1, z + 2.6), (3.6, z + 3.6), (2.6, z + 4.2), (core_r * 0.8, z + 4.4)]
    kit.lathe("pod", prof, pod, 24, (x, y, 0))
    kit.lathe("pod_glass", [(4.12, z + 1.5), (4.12, z + 2.4)], kit.M.window_glow, 24, (x, y, 0), caps=False)
    kit.lathe("pod_glass2", [(3.7, z + 3.0), (3.4, z + 3.5)], kit.M.window_glow, 24, (x, y, 0), caps=False)
    # SkyPod
    z2 = 447 * S
    kit.lathe("skypod", [(core_r * 0.7, z2 - 0.4), (1.6, z2), (1.6, z2 + 0.9), (core_r * 0.5, z2 + 1.2)], pod, 16, (x, y, 0))
    kit.lathe("skypod_glass", [(1.62, z2 + 0.2), (1.62, z2 + 0.7)], kit.M.window_glow, 16, (x, y, 0), caps=False)
    # antenna mast, red-and-white at the very top
    top = 553 * S
    kit.cyl("mast", (x, y, (z2 + 1.2 + top) / 2), 0.55, top - z2 - 1.2, concrete, 8, r2=0.2)
    kit.cyl("mast_tip", (x, y, top - 0.8), 0.22, 1.6, kit.mat("mast_red", "#C8322A", 0.6), 8)
    kit.ico("beacon", (x, y, top + 0.2), 0.2, kit.M.bulb)


def stadium(kit, x, y):
    """Domed stadium (retractable roof shown closed): white segmented dome."""
    wall = kit.mat("stadium_wall", "#CFC9BE", 0.8)
    roof = kit.mat("stadium_roof", "#F0F0EC", 0.5)
    kit.lathe("stadium", [(9.0, 0), (9.0, 5.0)], wall, 32, (x, y, 0), sx=1.0, sy=0.85)
    kit.lathe("stadium_roof", [(9.1, 5.0), (8.0, 7.2), (5.5, 9.0), (2.5, 9.8), (0, 10.0)], roof, 32, (x, y, 0), sx=1.0,
              sy=0.85)
    for k in range(4):
        a = math.radians(45 * k)
        kit.beam("roof_seam", (x + math.cos(a) * 9.1, y + math.sin(a) * 9.1 * 0.85, 5.0),
                 (x - math.cos(a) * 9.1, y - math.sin(a) * 9.1 * 0.85, 5.0), 0.01, roof)
    kit.lathe("stadium_band", [(9.05, 3.4), (9.05, 4.2)], kit.M.window_glow, 32, (x, y, 0), sx=1.0, sy=0.85, caps=False)
