"""French Guiana: an Ariane rocket at the Guiana Space Centre.

Drawn from general knowledge of published photos, shapes and colours
only: the European spaceport at Kourou, a white heavy launcher (Ariane
type, generic) on its launch table, a big central core with two white
solid boosters strapped to its sides and a rounded fairing on top; a
steel umbilical mast beside it, four tall lightning masts around the
pad, the concrete flame trench; flat tropical savanna and the dark
green rainforest wall behind. The national scene, placed at Cayenne,
60 km away. 1 unit = 2.5 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "kourou",
    "national_of": "GF",
    "title": "Guiana Space Centre",
    "places": ["cayenne-gf"],
    "lat": 5.2390, "lon": -52.7685, "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 3, 13),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("rocket_white", "#F1F1EE", 0.45)
    grey = kit.mat("rocket_grey", "#9AA0A6", 0.5)
    black = kit.mat("rocket_black", "#2A2C30", 0.5)
    concrete = kit.mat("pad_concrete", "#B9B6AE", 0.9)
    steel = kit.mat("mast_steel", "#C7372F", 0.6)
    forest = kit.mat("guiana_forest", "#24553A", 0.95)
    kit.diorama(52)
    kit.box("savanna", (0, 0, 0), (52, 52, 0.04), kit.mat("savanna", "#8FAE5C", 0.95), base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("pad", (0, 2.0, 0), (24.0, 22.0, 0.3), concrete, base=True)
    kit.box("trench", (0, 9.5, 0.3), (6.0, 7.0, 0.05), black, base=True)
    for k in range(9):   # the rainforest wall
        x = -24 + k * 6.0
        kit.ico("forest", (x, 23.0 + rnd.uniform(-1, 1), 2.0), rnd.uniform(3.6, 4.6), forest, squash=0.8)
    kit.box("forest_band", (0, 23.5, 0), (52, 5.0, 3.0), forest, base=True)

    # the launch table and the rocket
    rx, ry = 0.0, 3.0
    kit.box("launch_table", (rx, ry, 0.3), (10.0, 8.0, 2.0), grey, base=True)
    z0 = 2.3
    kit.cyl("core", (rx, ry, z0 + 12.0), 1.4, 24.0, white, 20)
    kit.cyl("core_band", (rx, ry, z0 + 14.0), 1.45, 0.4, black, 20)
    kit.cyl("interstage", (rx, ry, z0 + 25.0), 1.5, 2.0, black, 20, r2=1.4)
    kit.cyl("upper_stage", (rx, ry, z0 + 28.5), 1.55, 5.0, white, 20)
    kit.lathe("fairing", [(1.65, 0.0), (1.65, 4.0), (1.5, 5.4), (1.1, 6.6), (0.55, 7.5), (0.0, 7.9)], white, 20,
              loc=(rx, ry, z0 + 31.0))
    kit.box("flag_band", (rx, ry - 1.4, z0 + 20.0), (0.9, 0.08, 2.0), kit.mat("eu_blue", "#2E4E9E", 0.5),
            base=True)
    for sx in (-1, 1):   # the two boosters
        bx = rx + sx * 2.5
        kit.cyl("booster", (bx, ry, z0 + 9.5), 0.85, 19.0, white, 16)
        kit.lathe("booster_nose", [(0.85, 0.0), (0.7, 1.4), (0.3, 2.6), (0.0, 2.9)], white, 16,
                  loc=(bx, ry, z0 + 19.0))
        kit.cyl("booster_nozzle", (bx, ry, z0 - 0.6), 0.6, 1.2, black, 12, r2=0.85)
        kit.beam("booster_strut", (bx - sx * 0.85, ry, z0 + 17.0), (rx + sx * 1.4, ry, z0 + 17.5), 0.3, grey)
    kit.cyl("core_nozzle", (rx, ry, z0 - 0.6), 0.8, 1.2, black, 12, r2=1.0)

    # the umbilical mast to the right, lightning masts round the pad
    mx = rx + 7.5
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("mast_leg", (mx + sx * 1.2, ry + sy * 1.2, 0.3), (0.35, 0.35, 34.0), steel, base=True)
    for z in range(4, 34, 4):
        kit.box("mast_ring", (mx, ry, 0.3 + z), (2.8, 2.8, 0.3), steel, base=True)
        kit.beam("mast_brace", (mx - 1.2, ry - 1.2, 0.3 + z - 4), (mx + 1.2, ry - 1.2, 0.3 + z), 0.15, steel)
    for z in (12.0, 22.0, 30.0):
        kit.beam("umbilical", (mx - 1.3, ry, z), (rx + 1.6, ry, z + 0.5), 0.35, grey)
    for (x, y) in ((-11.0, -7.0), (11.0, -7.0), (-11.0, 12.0), (11.0, 12.0)):
        kit.cyl("lightning_mast", (x, y, 20.0), 0.3, 40.0, grey, 8, r2=0.12)
    # low service buildings, floodlight towers
    kit.box("service", (-18.0, -6.0, 0.0), (8.0, 6.0, 4.0), kit.mat("service_white", "#E9E7E0", 0.8), base=True)
    kit.box("service_glow", (-18.0, -9.05, 1.2), (6.0, 0.1, 1.2), M.window_glow, base=True)
    for ang in (-140, -40):
        a = math.radians(ang)
        kit.floodlight((rx + math.cos(a) * 20, ry + math.sin(a) * 20, 6.0), (rx, ry, 18.0), energy=6000,
                       cone_deg=30)
    lamps(kit, ((-10, -16.5), (10, -16.5)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33", "van"), (12, 0, "#3E78B8")])
