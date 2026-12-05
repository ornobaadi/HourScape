"""Islamabad: Faisal Mosque (1986, Vedat Dalokay), at the foot of the
Margalla Hills.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
no dome; the prayer hall is a white concrete "Bedouin tent", a square
whose four sides rise into tall triangular gables, its roof folded into
eight triangular planes meeting at a peak; four very slender pencil
minarets (published 88 m) of Turkish style stand at the corners, each with
one balcony and a long pointed cone; the green Margalla Hills behind.
Hall published ~ 5,000 m2 and ~ 40 m high. 1 unit = 3 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "islamabad",
    "title": "Faisal Mosque",
    "places": ["islamabad-pk", "rawalpindi-pk"],
    "lat": 33.7295, "lon": 73.0372, "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.5, 0, 14),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("faisal_concrete", "#EEEBE3", 0.6)
    trim = kit.mat("faisal_trim", "#C9C3B4", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("platform", (0, 0, 0), (34, 30, 0.9), trim, base=True)
    kit.box("courtyard", (0, -6, 0.9), (30, 14, 0.06), M.marble, base=True)
    kit.box("steps", (0, -15.6, 0), (12, 1.4, 0.45), trim, base=True)

    tent(kit, 0.0, 6.0, 0.9, concrete, trim)
    wash(kit, (0.0, 6.0, 0.9), 14.0, 9.0, energy=0.4)
    for sx in (-1, 1):
        for y in (-11.5, 13.0):
            minaret(kit, sx * 14.5, y, 0.9, concrete, trim)

    # the Margalla Hills, low and green, behind
    hill = kit.mat("margalla", "#4F6B4A", 0.95)
    for x, y, r in [(-18, 23, 9), (-2, 25, 10), (16, 23, 9)]:
        kit.ico("margalla_hill", (x, y, -1.0), r, hill, squash=0.5)
    for x, y in [(-22, -8), (-22, 4), (22, -6), (22, 6), (-20, -16), (20, -16)]:
        kit.tree(x, y, rnd.uniform(0.9, 1.1))
    lamps(kit, ((-14, -16.5), (14, -16.5)))
    traffic(kit, [(-14, 0, "#E8E4DA"), (2, 1, "#2E8B45", "taxi", {"roof": "#F2C230"}), (14, 0, "#3D6E9E", "van")])


def tent(kit, x, y, z, concrete, trim):
    """Square hall: four vertical gable walls and a roof of eight triangles,
    from the corners up to the gable peaks and the central peak."""
    a, h0, h1, h2 = 8.5, 1.6, 12.5, 13.6
    corners = [(-a, -a), (a, -a), (a, a), (-a, a)]
    mids = [(0, -a), (a, 0), (0, a), (-a, 0)]
    verts = [(cx, cy, 0) for cx, cy in corners]            # 0-3 ground
    verts += [(cx, cy, h0) for cx, cy in corners]          # 4-7 eaves
    verts += [(mx, my, h1) for mx, my in mids]             # 8-11 gable peaks
    verts += [(0, 0, h2)]                                  # 12 central peak
    faces = [[3, 2, 1, 0]]
    for i in range(4):
        j = (i + 1) % 4
        faces.append([i, j, 4 + j, 8 + i, 4 + i])          # gable wall
        faces.append([4 + i, 8 + i, 12])                   # roof, left of the gable
        faces.append([8 + i, 4 + j, 12])                   # roof, right of the gable
    kit.mesh("FaisalHall", verts, faces, concrete, loc=(x, y, z))
    # glazed triangles in the two gables the camera sees, and ribs on the folds
    glow = kit.M.window_glow
    for (mx, my), (nx, ny) in [((0, -a), (0, -1)), ((a, 0), (1, 0))]:
        px, py = x + mx + nx * 0.06, y + my + ny * 0.06
        tx, ty = -ny, nx
        tri = [(px - tx * 4.2, py - ty * 4.2, z + h0 + 0.4), (px + tx * 4.2, py + ty * 4.2, z + h0 + 0.4),
               (px, py, z + h1 - 2.4)]
        kit.mesh("gable_glass", tri, [[0, 1, 2]], glow)
        kit.box("door", (px - nx * 0.1, py - ny * 0.1, z), (3.0 if nx == 0 else 0.3, 0.3 if nx == 0 else 3.0, 2.0),
                kit.M.dark, base=True)
    for (cx, cy) in corners:
        kit.beam("fold_rib", (x + cx, y + cy, z + h0), (x, y, z + h2), 0.35, trim)
    for (mx, my) in mids:
        kit.beam("gable_rib", (x + mx, y + my, z + h1), (x, y, z + h2), 0.3, trim)
    kit.cyl("finial", (x, y, z + h2 + 0.9), 0.1, 1.8, kit.M.gold, 6)


def minaret(kit, x, y, z, concrete, trim):
    """Turkish pencil minaret: a fluted shaft, one balcony, a long cone."""
    h = 24.0
    kit.cyl("minaret_base", (x, y, z + 1.0), 1.0, 2.0, trim, 8)
    kit.cyl("minaret", (x, y, z + 2.0 + h / 2), 0.7, h, concrete, 12, r2=0.6)
    kit.cyl("balcony", (x, y, z + 2.0 + h * 0.78), 1.05, 0.4, trim, 12)
    kit.cyl("balcony_rail", (x, y, z + 2.0 + h * 0.78 + 0.45), 1.0, 0.5, concrete, 12)
    kit.cyl("cone", (x, y, z + 2.0 + h + 2.6), 0.62, 5.2, concrete, 12, r2=0.0)
    kit.cyl("finial", (x, y, z + 2.0 + h + 5.6), 0.06, 1.0, kit.M.gold, 6)
