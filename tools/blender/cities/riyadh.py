"""Riyadh: the Kingdom Centre: a dark glass tower whose top opens into a
great inverted parabola, crossed by a skybridge, on its mall podium; date
palms, white Land Cruisers.

Checked against the Wikipedia photo this session (shape and colour only):
a slim tower of dark glass; its upper third splits into two arms that
curve up and meet at the top, leaving a parabolic opening outlined in
light at night; a skybridge spans the opening. From the article and
memory, not re-measured: 302 m, completed 2002 (Ellerbe Becket with
Omrania). Plan simplified to a rounded slab.
Scale: 1 unit = 5.3 m (tower ~57 units). Rights: see PROVENANCE.md."""
import math

from cities._common import lamps

CITY = {
    "id": "riyadh",
    "national_of": "SA",
    "title": "Kingdom Centre",
    "places": ["riyadh-sa"],
    "lat": 24.7114,
    "lon": 46.6744,
    "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 25),
}

S = 1 / 5.3


def build(kit):
    M, rnd = kit.M, kit.rnd
    glass = kit.mat("kc_glass", "#2C3541", 0.12)
    sand = kit.mat("riyadh_stone", "#D8C6A3", 0.85)
    kit.set_walls(["#E3D3B4", "#D7C5A2", "#CDBB98", "#E9DEC6"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)   # King Fahd Road
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -2, 0), (50, 30, 0.06), kit.mat("riyadh_paving", "#D9CDB5"), base=True)
    kit.box("podium", (3.0, 6.0, 0), (34, 16, 4.2), sand, base=True)
    kit.box("podium_glass", (3.0, -2.05, 0.6), (30, 0.1, 2.6), kit.M.window_glow, base=True)

    kingdom_centre(kit, 3.0, 6.0, glass)

    for x in (-22, -16, -10, 16, 22):  # date palms in rows
        for y in (-15.0, -10.5):
            kit.palm(x, y, rnd.uniform(0.85, 1.0), lean=0.04)
    for x in (-23.0, 23.5):
        kit.building(x, 14.0, 5.0, 8.0, rnd.uniform(8, 14), rooftop_tank=0.4, stair_room=0.5)
    lamps(kit, ((-14, -16.5), (2, -16.5), (16, -16.5), (-6, -4), (12, -4)))
    for x, lane, col, kind in [(-16, 0, "#F2F0EA", "van"), (-4, 1, "#F2F0EA", "car"), (8, 0, "#1E1F22", "car"),
                               (19, 1, "#F2F0EA", "van")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, kind)


def kingdom_centre(kit, x, y, glass):
    e = kit.empty("KingdomCentre", (x, y, 4.2))
    top, split, apex_in = 53.0, 34.0, 49.5
    wo0 = 7.2                      # half-width at the base
    D = 5.0                        # depth (front to back)

    def outer(z):
        # straight sides with a gentle taper, then a parabola to the tip
        if z <= split:
            return wo0 - 0.9 * z / split
        t = (z - split) / (top - split)
        return (wo0 - 0.9) * math.sqrt(max(0.0, 1 - t)) ** 1.15

    def inner(z):
        if z <= split or z >= apex_in:
            return 0.0
        t = (z - split) / (apex_in - split)
        return 4.6 * math.sqrt(max(0.0, 1 - t))

    steps = 28
    zs = [split + (top - split) * i / steps for i in range(steps + 1)]
    # body below the split: one slab with rounded ends
    plan = []
    for i in range(9):  # right end cap
        a = -math.pi / 2 + math.pi * i / 8
        plan.append(((wo0 - D / 2) + math.cos(a) * D / 2, math.sin(a) * D / 2))
    for i in range(9):  # left end cap
        a = math.pi / 2 + math.pi * i / 8
        plan.append((-(wo0 - D / 2) + math.cos(a) * D / 2, math.sin(a) * D / 2))
    kit.prism("shaft", plan, split, glass, parent=e, top_scale=(wo0 - 0.9) / wo0)
    # the two arms: polygons in the facade plane, extruded through the depth
    inner_edge = [(inner(z), z) for z in zs if z < apex_in] + [(0.0, apex_in)]
    outer_edge = [(outer(z), z) for z in reversed(zs)]
    for side in (1, -1):
        arm = [(side * px, pz) for px, pz in inner_edge + outer_edge]
        if side > 0:
            arm = list(reversed(arm))  # counter-clockwise in the facade plane
        kit.prism("arm", arm, D * 0.92, glass, parent=e, loc=(0, D * 0.46, 0), rot=(math.pi / 2, 0, 0))
    # the skybridge across the opening
    zb = split + (apex_in - split) * 0.45
    w = inner(zb)
    kit.box("skybridge", (0, 0, zb - 0.6), (2 * w + 0.6, D * 0.55, 1.2), kit.mat("kc_bridge", "#454E5A", 0.3), e,
            base=True)
    kit.box("skybridge_glass", (0, -D * 0.28, zb - 0.35), (2 * w, 0.06, 0.6), kit.M.window_glow, e, base=True)
    # the lit outline of the opening
    rim = kit.mat("kc_rim", "#9DB6D2", 0.3, "#BFD8FF", 5.0, night=True)
    ring = [(inner(z), z) for z in zs if inner(z) > 0] + [(0.0, apex_in)]
    for side in (1, -1):
        for (x0, z0), (x1, z1) in zip(ring, ring[1:]):
            kit.beam("rim", (side * x0, -D * 0.47, z0), (side * x1, -D * 0.47, z1), 0.16, rim, e)
    # floor lines on the glass, faintly lit at night
    lines = kit.mat("kc_lines", "#3B4654", 0.3, "#FFE0B0", 0.8, night=True)
    for z in range(2, int(split), 2):
        w = outer(z) - D / 2
        kit.box("floor_line", (0, -D / 2 - 0.02 + 0.02 * (z / split), z), (2 * w, 0.06, 0.12), lines, e, base=True)
