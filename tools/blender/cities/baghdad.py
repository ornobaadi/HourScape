"""Baghdad: the Al-Shaheed Monument (1983, Saman Kamal and Ismail Fatah
Al Turk).

Checked against Wikipedia (Al-Shaheed Monument; 5 Dec 2026), shapes and
colours only: a 40 m dome of turquoise glazed tiles in the Abbasid manner,
split down the middle with the two halves pulled apart and offset; an
eternal flame burns in the gap under an Iraqi flag; the dome stands on a
round platform in an artificial lake, a museum below. 1 unit = 2.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "baghdad",
    "national_of": "IQ",
    "title": "Al-Shaheed Monument",
    "places": ["baghdad-iq"],
    "lat": 33.3436, "lon": 44.4475, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 9),
}

# the dome's outline, (radius, height), bottom to top: a tall, slightly
# swelling Abbasid profile closing to a point
PROFILE = [(8.6, 0.0), (8.9, 2.5), (8.8, 5.0), (8.1, 8.0), (6.8, 10.8), (5.0, 13.2), (3.0, 15.0), (1.2, 16.4),
           (0.0, 17.2)]


def half_dome(kit, name, center, a0, outer, cut, segs=14):
    """Half a dome of revolution, angles a0 .. a0 + pi, with its flat cut face."""
    cx, cy, cz = center
    verts, faces, rings = [], [], []
    for r, z in PROFILE:
        ring = []
        for i in range(segs + 1):
            a = a0 + math.pi * i / segs
            ring.append(len(verts))
            verts.append((cx + r * math.cos(a), cy + r * math.sin(a), cz + z))
        rings.append(ring)
    for k in range(len(rings) - 1):
        lo, hi = rings[k], rings[k + 1]
        for i in range(segs):
            if PROFILE[k + 1][0] == 0:
                faces.append([lo[i], lo[i + 1], hi[i]])
            else:
                faces.append([lo[i], lo[i + 1], hi[i + 1], hi[i]])
    faces.append(list(reversed(rings[0])))  # the bottom, a half disc
    kit.mesh(name, verts, faces, outer)
    # the cut face: up one edge of the split, down the other
    pts = [rings[k][0] for k in range(len(rings))] + [rings[k][segs] for k in reversed(range(len(rings) - 1))]
    face = [verts[i] for i in pts]
    kit.mesh(name + "_cut", face, [list(range(len(pts)))], cut)
    # and the same face wound the other way, a hair apart, so it reads from either side
    kit.mesh(name + "_cut_back", [(x + 0.03 * math.cos(a0 + math.pi / 2), y + 0.03 * math.sin(a0 + math.pi / 2), z)
                                  for x, y, z in face], [list(reversed(range(len(pts))))], cut)


def build(kit):
    M, rnd = kit.M, kit.rnd
    turquoise = kit.mat("shaheed_turquoise", "#2E9FB8", 0.25)
    inner = kit.mat("shaheed_inner", "#9AA6AE", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lake", (0, 1.0, 0.04), (46, 30, 0.06), kit.mat("shaheed_lake", "#3D7FA6", 0.1), base=True)
    kit.box("lakeside", (0, -15.5, 0), (46, 3.0, 0.15), M.stone, base=True)
    kit.cyl("platform", (0, 2.0, 0.6), 13.5, 1.2, kit.mat("shaheed_platform", "#E5DED0"), 40)
    kit.cyl("platform_step", (0, 2.0, 0.2), 14.5, 0.4, M.stone, 40)
    # a causeway from the shore
    kit.box("causeway", (0, -10.0, 0), (4.0, 9.0, 1.2), M.stone, base=True)

    # the two halves, pulled apart and offset
    half_dome(kit, "ShaheedWest", (-1.8, 4.6, 1.2), math.pi / 2, turquoise, inner)
    half_dome(kit, "ShaheedEast", (1.8, -0.6, 1.2), -math.pi / 2, turquoise, inner)
    # the eternal flame and the flag in the gap
    kit.cyl("flame_base", (0, 2.0, 1.6), 0.9, 0.8, M.stone, 12)
    kit.cyl("flame", (0, 2.0, 2.6), 0.45, 1.4, M.bulb, 8, r2=0.0)
    kit.cyl("flagpole", (0, 2.0, 8.0), 0.09, 13.0, M.pole, 6)
    for i, col in enumerate(["#CE1126", "#F4F4F4", "#111111"]):
        kit.box("flag_band", (0.9, 2.0, 13.4 - i * 0.45), (1.8, 0.05, 0.45), kit.mat(f"iq_flag{i}", col), base=True)
    wash(kit, (0, 2.0, 1.2), 22.0, 13.0, energy=0.35)

    for x in range(-22, 23, 4):
        if abs(x) > 4:
            kit.palm(x, -17.0, 0.75)
    for y in range(-8, 17, 6):
        kit.palm(-23.0, y, 0.8)
        kit.palm(23.0, y, 0.8)
    lamps(kit, ((-3, -14.5), (3, -14.5), (-12, -16.5), (12, -16.5)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#C9A227", "taxi", {"roof": "#F2F0EA"}), (15, 0, "#4A5568", "van")])
