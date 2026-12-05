"""Kuala Lumpur: the Petronas Twin Towers over KLCC Park and its lake.

Proportions (from memory of published figures, not verified this session): 451.9 m, 88 floors; floor plan an
eight-pointed star (two overlapping squares) with rounded lobes in the
notches; the shafts step back in tiers, then a tapering crown and a
pinnacle; the double-decker skybridge links them at floors 41-42
(~170 m), braced by an A-frame. Clad in stainless steel.
Scale: 1 unit = 7.3 m (62 units)."""
import math

CITY = {
    "id": "kuala_lumpur",
    "national_of": "MY",
    "title": "Petronas Twin Towers",
    "places": ["kuala-lumpur-my"],
    "lat": 3.1579,
    "lon": 101.7116,
    "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 24),
}

S = 1 / 7.3


def star_plan(cx, cy, r):
    """Eight-pointed star with a rounded lobe in each notch (32 points)."""
    pts = []
    for k in range(32):
        a = 2 * math.pi * k / 32 + math.pi / 8
        phase = k % 4
        rr = r * (1.0 if phase == 0 else 0.86 if phase in (1, 3) else 0.8)
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return pts


def build(kit):
    M, rnd = kit.M, kit.rnd
    steel = kit.building_mat("petronas_steel", "#C9CED6", pitch=0.7, floor=0.95)
    trim = kit.mat("petronas_trim", "#DDE2E8", 0.3, "#E8F0FF", 1.6, night=True)
    kit.set_walls(["#D9D6CE", "#C3CCD6", "#E6E1D6", "#B5C2CF"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, 8, 0), (40, 22, 0.06), M.plaza, base=True)
    # KLCC Park lake with fountains in front
    kit.water(0, -9.5, 30, 9)
    jet = kit.mat("klcc_fountain", "#F4F8FF", 0.2, "#DDEBFF", 2.0, night=True)
    for i in range(7):
        kit.cyl("jet", (-9 + i * 3, -9.5, 1.0), 0.14, 2.0, jet, 6)

    for sx in (-1, 1):
        tower(kit, 2.0 + sx * 6.6, 8.0, steel, trim)
    skybridge(kit, 2.0, 8.0, trim)
    kit.box("podium", (2.0, 13.0, 0), (26, 7, 3.2), M.buildings[0], base=True)

    for x, yy in [(-21, -14), (-17, -12), (-22, -6), (21, -13), (17, -11), (22, -5), (-14, -15), (14, -15)]:
        kit.palm(x, yy, rnd.uniform(0.85, 1.0))
    for x, yy, w, h in [(-21.5, 6, 5, 18), (-21.5, 15, 5, 14), (22, 6, 5, 20), (22, 16, 5, 15)]:
        kit.building(x, yy, w, w, h, rooftop_tank=0, stair_room=0)
    for p in [(-16, -16.5), (16, -16.5), (-14, 3), (18, 3)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((2 + sx * 6.6 + 4, -3, 0.8), (2 + sx * 6.6, 8, 40), energy=13000, cone_deg=22)
    for x, lane, col in [(-14, 0, "#C8322A"), (-2, 1, "#E8E4DA"), (10, 0, "#3B4A5E"), (19, 1, "#C8322A")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col,
                    "taxi" if col == "#C8322A" else "car", roof="#F4F1E6" if col == "#C8322A" else None)


def tower(kit, x, y, steel, trim):
    r0 = 23 * S
    tiers = [  # (top m, radius factor)
        (170, 1.0), (240, 0.93), (300, 0.84), (330, 0.74), (355, 0.64), (375, 0.54),
    ]
    z0 = 0.0
    for top, f in tiers:
        h = top * S - z0
        kit.prism("tier", star_plan(x, y, r0 * f), h, steel, z=z0)
        kit.prism("tier_band", star_plan(x, y, r0 * f + 0.08), 0.35, trim, z=z0 + h - 0.35)
        z0 = top * S
    # tapering crown rings, then the pinnacle with its ball-and-rings
    for i in range(5):
        rr = r0 * (0.48 - i * 0.07)
        kit.cyl("crown", (x, y, z0 + 0.5 + i * 1.0), rr, 1.0, trim, 16, r2=rr * 0.88)
    z = z0 + 5.0
    kit.cyl("pinnacle", (x, y, z + 3.2), 0.3, 6.4, trim, 8, r2=0.05)
    for k in range(3):
        kit.cyl("ring", (x, y, z + 1.0 + k * 0.9), 0.6 - k * 0.12, 0.2, trim, 12)
    kit.ico("orb", (x, y, z + 3.8), 0.4, trim)


def skybridge(kit, x, y, trim):
    z = 170 * S
    gap = 2 * 6.6 - 2 * 23 * S * 0.8
    kit.box("bridge", (x, y, z), (gap + 1.0, 1.4, 1.6), kit.M.window_glow, base=True)
    kit.box("bridge_roof", (x, y, z + 1.6), (gap + 1.2, 1.6, 0.25), trim, base=True)
    for sx in (-1, 1):  # A-frame legs down to the towers
        kit.beam("a_leg", (x, y, z), (x + sx * (gap / 2 + 0.1), y, z - 7.0), 0.3, trim)
