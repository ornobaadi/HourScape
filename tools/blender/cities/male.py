"""Male: the Islamic Centre (Grand Friday Mosque).

Checked against Wikipedia (Islamic Centre (Maldives); 6 Dec 2026) and its
photo, shapes and colours only: a white mosque raised on a broad flight
of steps, its front a tall pointed arch framed by a sunburst of white
fins, under a big gold dome; beside it a tall slim white minaret banded
with a dark zig-zag; the dense island town of tall narrow pastel blocks
around and the turquoise lagoon in front. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "male",
    "national_of": "MV",
    "title": "Islamic Centre",
    "places": ["male-mv"],
    "lat": 4.1755, "lon": 73.5093, "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("mosque_white", "#F5F4F0", 0.55)
    gold = kit.mat("mosque_gold", "#D8A73A", 0.3)
    dark = kit.mat("minaret_band", "#2F3B46", 0.5)
    lagoon = kit.mat("lagoon", "#3FB0B8", 0.12)
    kit.diorama(52)
    kit.box("lagoon", (0, -22.0, 0), (52, 8.0, 0.07), lagoon, base=True)
    kit.box("harbour_wall", (0, -17.6, 0), (52, 0.9, 0.6), M.stone, base=True)
    kit.road(-14.5, 5.0, 52)
    kit.box("footpath", (0, -11.3, 0), (52, 1.4, 0.18), M.stone, base=True)
    for x in (-14.0, 10.0):
        kit.boat(x, -22.0, 0.1, 6.0, "#F2F0EA")

    cx, cy = 0.0, 5.0
    # the stepped base
    for k in range(4):
        kit.box("steps", (cx, cy - 1.0 - k * 0.0, 0.06 + k * 0.5), (20.0 - k * 1.2, 16.0 - k * 1.6, 0.5), white,
                base=True)
    z0 = 2.06
    kit.box("mosque", (cx, cy + 1.0, z0), (16.0, 12.0, 8.0), white, base=True)
    kit.box("mosque_cornice", (cx, cy + 1.0, z0 + 8.0), (16.6, 12.6, 0.6), white, base=True)
    # the sunburst front: fins fanning round a tall pointed arch
    fy = cy + 1.0 - 6.0
    kit.opening("great_arch", (cx, fy + 0.05, z0), 5.0, 8.4, 0.3, M.window_glow)
    for k in range(9):
        a = math.radians(20 + k * 17.5)
        r0, r1 = 4.6, 7.2
        p0 = (cx + r0 * math.cos(a), fy - 0.25, z0 + 4.5 + r0 * math.sin(a))
        p1 = (cx + r1 * math.cos(a), fy - 0.25, z0 + 4.5 + r1 * math.sin(a))
        kit.beam("sun_fin", p0, p1, 0.5, white, d=0.6)
    # the gold dome on its drum
    kit.cyl("drum", (cx, cy + 2.0, z0 + 8.6 + 1.0), 4.8, 2.0, white, 20)
    kit.dome("gold_dome", (cx, cy + 2.0, z0 + 10.6), 4.8, gold, h=5.2, segs=20)
    kit.cyl("dome_finial", (cx, cy + 2.0, z0 + 16.4), 0.12, 1.4, gold, 6)

    # the minaret, front left
    tx, ty = cx - 11.5, cy - 3.0
    kit.cyl("minaret", (tx, ty, 0.06 + 10.0), 1.0, 20.0, white, 10)
    for k in range(8):   # the zig-zag band: alternating tilted dark blocks
        z = 3.0 + k * 1.1
        kit.box("zigzag", (tx, ty, z), (2.12, 2.12, 0.35), dark, base=True, rot=(0.25 * (-1) ** k, 0, math.pi / 4))
    kit.cyl("minaret_balcony", (tx, ty, 20.3), 1.6, 0.5, white, 10)
    kit.cyl("minaret_top", (tx, ty, 20.55 + 1.4), 0.75, 2.8, white, 10)
    kit.cyl("minaret_cap", (tx, ty, 23.35 + 1.1), 0.85, 2.2, gold, 10, r2=0.0)

    # the dense island town: tall narrow pastel blocks
    kit.set_walls(["#F0D9B5", "#CFE3DC", "#F2C9C0", "#E8E3D4", "#D4DDEB", "#F3E3A6"])
    for (x, y, w, h) in ((-21.0, -4.0, 6.0, 10.0), (-21.0, 4.0, 6.0, 18.0), (-21.0, 13.0, 6.0, 12.0),
                         (-20.0, 22.0, 8.0, 16.0), (-10.0, 22.0, 6.0, 20.0), (1.0, 22.5, 7.0, 15.0),
                         (11.0, 22.0, 6.0, 19.0), (20.5, 22.0, 7.0, 13.0), (21.0, 12.0, 6.0, 17.0),
                         (21.0, 3.0, 6.0, 11.0), (21.0, -5.0, 6.0, 8.0)):
        kit.building(x, y, w, 6.0 if abs(y) > 20 else 7.0, h, rooftop_tank=0.6, stair_room=0.4)
    for x in (-15.0, 14.0):
        kit.palm(x, -8.5, 0.9)
    wash(kit, (cx, cy, z0), 16.0, 10.0, energy=0.22)
    lamps(kit, ((-6, -10.0), (6, -10.0), (-16, -10.0), (16, -10.0)))
    for x, lane, col in ((-16, 0, "#E8C547"), (-3, 1, "#F2F0EA"), (9, 0, "#C9302C"), (19, 1, "#2B2D33")):
        kit.vehicle(x, -13.3 if lane == 0 else -15.7, 0 if lane == 0 else math.pi, col)
