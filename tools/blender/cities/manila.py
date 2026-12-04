"""Manila: the Rizal Monument in Rizal Park: a slender granite obelisk on
a stepped base with the bronze figure of José Rizal at its foot, flanked
by Philippine flags; Manila Bay behind; jeepneys on Roxas Boulevard.

Checked against the Wikipedia photo this session (shape only): a tall,
slender obelisk on a tiered granite plinth with a bronze sculpture group
at the front of the base, a long paved approach with stanchions, rows
of flagpoles with Philippine flags either side, clipped shrubs. From
memory, not verified: by Richard Kissling, unveiled 1913, ~12.7 m
(enlarged here to read as the hero). Jeepney styling is generic."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "manila",
    "title": "Rizal Monument",
    "places": ["manila-ph"],
    "lat": 14.5819,
    "lon": 120.9770,
    "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (2.5, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("rizal_granite", "#C8C2B6", 0.8)
    granite_dk = kit.mat("rizal_granite_dk", "#A79F92", 0.8)
    bronze = kit.mat("rizal_bronze", "#4C4032", 0.45)
    kit.set_walls(["#E9E1D0", "#D9DCD3", "#E8D7C4", "#CFD7DE"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("approach", (0, -8.0, 0), (14, 20, 0.06), kit.mat("rizal_paving", "#D8C3B0"), base=True)
    kit.box("plaza", (0, 5.0, 0), (24, 8, 0.06), kit.mat("rizal_paving", "#D8C3B0"), base=True)
    bay = kit.mat("manila_bay", "#4C86A8", 0.12)
    kit.box("bay", (0, 21.0, 0.07), (52, 10, 0.06), bay, base=True)
    kit.box("baywalk", (0, 15.6, 0), (52, 1.0, 0.6), M.stone, base=True)

    monument(kit, 0.0, 5.0, granite, granite_dk, bronze)
    wash(kit, (0.0, 5.0, 0.0), 20.0, 4.0, energy=0.7)

    # stanchions and chain along the approach
    for k in range(5):
        for sx in (-1, 1):
            kit.cyl("stanchion", (sx * 5.0, -15.0 + k * 3.2, 0.5), 0.1, 1.0, M.steel, 8)
    # flags: rows of poles either side
    ph = [kit.mat("ph_blue", "#0038A8", 0.6), kit.mat("ph_red", "#CE1126", 0.6), kit.mat("ph_white", "#F4F4F0", 0.6)]
    for sx in (-1, 1):
        for k in range(4):
            fx, fy = sx * (9.0 + k * 3.2), 2.0 - k * 1.2
            kit.cyl("flagpole", (fx, fy, 4.0), 0.07, 8.0, M.steel, 6)
            kit.box("flag_blue", (fx + 0.9, fy, 7.05), (1.6, 0.05, 0.42), ph[0], base=True)
            kit.box("flag_red", (fx + 0.9, fy, 6.63), (1.6, 0.05, 0.42), ph[1], base=True)
            kit.prism("flag_tri", [(0, 0), (0.8, 0.42), (0, 0.84)], 0.06, ph[2], parent=None,
                      loc=(fx + 0.1, fy + 0.03, 6.63), rot=(math.pi / 2, 0, 0))
    # clipped shrubs and trees
    for k in range(6):
        for sx in (-1, 1):
            kit.ico("shrub", (sx * 7.2, -14.0 + k * 3.0, 0.6), 0.8, M.leaves[1], squash=0.8)
    for x, y in [(-22, -14), (-18, -6), (-23, 4), (21, -14), (18, -6), (23, 5), (-20, 12), (20, 12)]:
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    for x in (-12, 12):
        kit.palm(x, 12.5, 0.9)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-6, -4), (6, -4)))
    for x, lane, body in [(-16, 0, "#C9CFD6"), (-4, 1, "#2B6BB5"), (10, 0, "#C8322A")]:
        jeepney(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, body)
    kit.vehicle(20, -23.8, math.pi, "#E8E4DA", "car")


def monument(kit, x, y, granite, dk, bronze):
    e = kit.empty("RizalMonument", (x, y, 0))
    for k, (w, h) in enumerate([(9.0, 0.6), (7.6, 0.6), (6.2, 0.6)]):
        kit.box("step", (0, 0, k * 0.6), (w, w, h), dk, e, base=True)
    kit.box("pedestal", (0, 0, 1.8), (4.6, 4.6, 3.6), granite, e, base=True)
    kit.box("pedestal_cap", (0, 0, 5.4), (5.0, 5.0, 0.5), dk, e, base=True)
    kit.box("plaque", (0, -2.31, 2.6), (2.2, 0.05, 1.4), bronze, e, base=True)
    # the obelisk
    kit.prism("obelisk", [(-1.2, -1.2), (1.2, -1.2), (1.2, 1.2), (-1.2, 1.2)], 15.5, granite, z=5.9, parent=e,
              top_scale=0.55)
    kit.prism("pyramidion", [(-0.66, -0.66), (0.66, -0.66), (0.66, 0.66), (-0.66, 0.66)], 1.2, granite, z=21.4,
              parent=e, top_scale=0.02)
    kit.box("star_band", (0, 0, 17.0), (1.95, 1.95, 0.35), bronze, e, base=True)
    # bronze group: Rizal standing in his overcoat on the front of the base,
    # with smaller figures at his feet
    kit.box("figure_plinth", (0, -3.2, 1.8), (2.2, 1.6, 1.4), granite, e, base=True)
    kit.lathe("overcoat", [(0.55, 3.2), (0.5, 4.2), (0.42, 5.1), (0.35, 5.5), (0, 5.55)], bronze, 12, (0, -3.2, 0), e)
    kit.ico("head", (0, -3.2, 5.8), 0.26, bronze, e)
    kit.box("book", (0.36, -3.4, 4.6), (0.2, 0.32, 0.4), bronze, e, base=True)
    for sx in (-1, 1):
        kit.lathe("figure", [(0.34, 1.8), (0.3, 2.6), (0.2, 3.1), (0, 3.15)], bronze, 10, (sx * 1.6, -2.6, 0), e)
        kit.ico("figure_head", (sx * 1.6, -2.6, 3.3), 0.16, bronze, e)
    # sentries
    for sx in (-1, 1):
        kit.box("sentry", (sx * 3.4, -4.8, 0), (0.45, 0.35, 1.55), kit.mat("sentry_uniform", "#E9E6DC", 0.6), e,
                base=True)
        kit.ico("sentry_cap", (sx * 3.4, -4.8, 1.75), 0.2, kit.M.dark, e)


def jeepney(kit, x, y, yaw, body_hex):
    """Long-nosed, chrome-trimmed jeepney with a canopy roof and side
    windows open; horse ornaments on the bonnet."""
    e = kit.empty("jeepney", (x, y, 0.06), (0, 0, yaw))
    body = kit.mat(f"jeep_{body_hex}", body_hex, 0.4)
    chrome = kit.mat("chrome", "#D9DDE2", 0.15)
    trim = kit.mat("jeep_trim", "#E7B32A", 0.4)
    kit.box("cab_body", (-0.6, 0, 0.4), (4.6, 2.0, 1.1), body, e, base=True)
    kit.box("bonnet", (2.3, 0, 0.4), (1.6, 1.6, 0.9), chrome, e, base=True)
    kit.box("grille", (3.12, 0, 0.45), (0.08, 1.4, 0.7), chrome, e, base=True)
    kit.box("windows", (-0.6, 0, 1.5), (4.4, 2.04, 0.55), kit.mat("glass", "#2C3A4E", 0.2), e, base=True)
    kit.box("roof", (-0.6, 0, 2.05), (4.8, 2.1, 0.18), body, e, base=True)
    kit.box("roof_trim", (-0.6, 0, 2.23), (4.6, 1.9, 0.1), trim, e, base=True)
    kit.box("stripe", (-0.6, 0, 1.0), (4.62, 2.04, 0.14), trim, e, base=True)
    for sy in (-0.35, 0.35):
        kit.box("horse", (2.6, sy, 1.3), (0.4, 0.06, 0.35), chrome, e, base=True)
    for wx in (-2.0, 2.2):
        for wy in (-0.95, 0.95):
            kit.cyl("wheel", (wx, wy, 0.38), 0.38, 0.25, kit.M.tire, 10, e, (math.pi / 2, 0, 0))
    return e
