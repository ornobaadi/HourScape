"""Vancouver: Canada Place's five white sails on its pier in Burrard
Inlet, a cruise ship alongside, a floatplane, and the snow-capped North
Shore mountains across the water.

Checked against the Wikipedia photo this session (shape and colour only):
a long, low white pier building with five tall tent-like white sails
in a row along its roof (like a ship under sail), the curved Pan Pacific
hotel tower at the landward end. Sizes not verified; the mountains are a
compressed backdrop. Opened 1986 (Zeidler Roberts, with others).
Rights: see PROVENANCE.md."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "vancouver",
    "title": "Canada Place",
    "places": ["vancouver-ca"],
    "lat": 49.2888,
    "lon": -123.1111,
    "tz_hours": -8,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.0, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("sail_white", "#F4F3EE", 0.6, "#FFF1D6", 0.9, night=True)
    concrete = kit.mat("cp_concrete", "#D9D6CF", 0.8)
    kit.set_walls(["#D3D8DD", "#C5CDD5", "#E1DDD5", "#BCC6CE"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("waterfront", (0, -14.0, 0), (52, 8, 0.06), M.plaza, base=True)
    inlet = kit.mat("burrard", "#3F6F8E", 0.12)
    kit.box("inlet", (0, 8.0, 0.07), (52, 36, 0.06), inlet, base=True)
    kit.box("seawall", (0, -9.8, 0), (52, 0.6, 0.9), M.stone, base=True)

    pier(kit, -3.0, 4.0, white, concrete)
    wash(kit, (-3.0, 4.0, 0.0), 14.0, 14.0, energy=0.8)
    cruise_ship(kit, 10.5, 5.0)
    floatplane(kit, -17.0, 3.0, 0.4)

    # North Shore mountains
    rock = kit.mat("ns_forest", "#3E5E4A", 0.95)
    snow = kit.mat("ns_snow", "#F1F3F5", 0.7)
    for cx, w, h in [(-19, 14, 13), (-6, 16, 17), (9, 14, 14), (21, 12, 11)]:
        base = [(cx - w / 2, 21.0), (cx + w / 2, 21.0), (cx + w * 0.3, 25.8), (cx - w * 0.3, 25.8)]
        kit.prism("mountain", base, h * 0.72, rock, top_scale=0.32)
        top = [(cx + (px - cx) * 0.32, 23.4 + (py - 23.4) * 0.32) for px, py in base]
        kit.prism("snowcap", top, h * 0.28, snow, z=h * 0.72, top_scale=0.05)
    # downtown edge and conifers on the waterfront
    for x in (-23.0, 17.0, 22.5):
        kit.building(x, -15.0, 5.0, 5.0, rnd.uniform(16, 26), rooftop_tank=0, stair_room=0.4)
    for x in (-12, -6, 5, 11):
        kit.conifer(x, -12.5, rnd.uniform(0.8, 1.0))
    lamps(kit, ((-15, -16.5), (0, -16.5), (14, -16.5)))
    for x, lane, col, kind in [(-14, 0, "#E8E4DA", "car"), (-2, 1, "#2B5DA8", "bus"), (9, 0, "#C8322A", "car"),
                               (19, 1, "#1E1F22", "car")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, kind)


def tent(kit, name, loc, r, h, mat, parent, sx=1.0, sy=1.0):
    """A tensile sail: concave cone to a sharp peak."""
    prof = [(r, 0), (r * 0.62, h * 0.22), (r * 0.36, h * 0.48), (r * 0.16, h * 0.76), (0.05, h)]
    kit.lathe(name, prof, mat, 12, loc, parent, sx=sx, sy=sy)


def pier(kit, x, y, white, concrete):
    e = kit.empty("CanadaPlace", (x, y, 0))
    L, W = 30.0, 11.0
    kit.box("deck", (0, 0, 0), (W, L, 1.6), concrete, e, base=True)
    kit.box("hall", (0, 0, 1.6), (W - 1.0, L - 2.0, 3.4), kit.M.window_glow, e, base=True)
    kit.box("roof", (0, 0, 5.0), (W - 0.6, L - 1.6, 0.5), white, e, base=True)
    for k in range(9):  # vertical fins along the glazed hall
        for sx in (-1, 1):
            kit.box("fin", (sx * (W - 1.0) / 2, -L / 2 + 2 + k * (L - 4) / 8, 1.6), (0.25, 0.35, 3.4), white, e,
                    base=True)
    # the five sails, the bow one tallest
    for i, (dy, r, h) in enumerate([(-10.5, 3.2, 10.5), (-5.2, 3.3, 11.5), (0.0, 3.4, 12.5), (5.2, 3.4, 12.0),
                                    (10.8, 3.6, 13.5)]):
        tent(kit, "sail", (0, dy, 5.5), r, h, white, e, sx=1.25, sy=1.0)
        for sx in (-1, 1):  # mast stays to the deck edges
            kit.beam("stay", (sx * 4.6, dy, 5.5), (0, dy, 5.5 + h * 0.86), 0.06, kit.M.iron, e)
    # the domed IMAX / hotel block at the landward end
    kit.box("hotel_podium", (0, -L / 2 - 2.5, 0), (W + 2, 5, 6), concrete, e, base=True)
    kit.prism("pan_pacific", [(-6, -L / 2 - 5.0), (6, -L / 2 - 5.0), (5, -L / 2 - 1.4), (0, -L / 2 - 0.6),
                              (-5, -L / 2 - 1.4)], 22.0, kit.mat("pp_glass", "#8FA9BE", 0.2), z=6.0, parent=e)
    for z in range(8, 28, 2):
        kit.prism("pp_band", [(-6.05, -L / 2 - 5.05), (6.05, -L / 2 - 5.05), (5.05, -L / 2 - 1.35), (0, -L / 2 - 0.55),
                              (-5.05, -L / 2 - 1.35)], 0.35, white, z=z, parent=e)
    kit.dome("imax_dome", (4.0, L / 2 - 1.5, 5.5), 2.4, white, segs=20, parent=e)


def cruise_ship(kit, x, y):
    e = kit.empty("CruiseShip", (x, y, -0.2))
    hull_w = kit.mat("cruise_white", "#F3F3F0", 0.45)
    navy = kit.mat("cruise_navy", "#1E2D4A", 0.5)
    L, B = 26.0, 5.2
    pts = [(-B / 2, -L / 2), (B / 2, -L / 2), (B / 2, L / 2 - 4), (0, L / 2), (-B / 2, L / 2 - 4)]
    kit.prism("hull", pts, 2.2, navy, parent=e)
    kit.prism("hull_upper", pts, 1.6, hull_w, z=2.2, parent=e)
    for k in range(5):
        kit.box("deck_tier", (0, -1.5 - k * 0.6, 3.8 + k * 1.1), (B - 0.6 - k * 0.3, L - 8 - k * 2.2, 1.1), hull_w, e,
                base=True)
        kit.box("balconies", (B / 2 - 0.32 - k * 0.15, -1.5 - k * 0.6, 4.1 + k * 1.1), (0.06, L - 8.4 - k * 2.2, 0.5),
                kit.M.window_glow, e, base=True)
    kit.box("funnel", (0, -8.0, 9.3), (1.6, 2.4, 2.0), kit.mat("funnel_red", "#B8322A", 0.5), e, base=True)


def floatplane(kit, x, y, yaw):
    e = kit.empty("Floatplane", (x, y, 0.15), (0, 0, yaw))
    body = kit.mat("plane_yellow", "#E7B53A", 0.45)
    for sy in (-0.8, 0.8):
        kit.box("float", (0, sy, 0.2), (4.2, 0.4, 0.35), kit.M.steel, e, base=True)
        kit.beam("strut", (0.3, sy, 0.5), (0.3, sy * 0.4, 1.3), 0.08, kit.M.iron, e)
    kit.box("fuselage", (0.2, 0, 1.3), (3.6, 0.8, 0.8), body, e, base=True)
    kit.box("wing", (0.6, 0, 2.15), (1.1, 6.0, 0.12), body, e, base=True)
    kit.box("tail", (-1.6, 0, 1.9), (0.6, 0.1, 0.9), body, e, base=True)
