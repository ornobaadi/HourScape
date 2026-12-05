"""Amsterdam: the Rijksmuseum seen from Museumplein: Cuypers' red-brick
palace with its two towers, the central block over the vaulted passage that
cyclists ride straight through, the long wings with glass-roofed courts,
and the long reflecting pool in front. Bicycles, a tram.

Checked against the Wikipedia photo this session (south facade, shape
and colour only): red brick banded and dressed in pale stone; two square
towers with steep, truncated slate roofs, dormers and gilded finials; a
taller central block with a slate roof and stone-framed arched windows
over a big round-arched central passage flanked by two smaller ones;
lower wings with dark mansard roofs and glazed skylights. From memory,
not verified: P. J. H. Cuypers, opened 1885; the facade is ~135 m long.
Scale: about 1 unit = 3 m, length compressed to fit the tile."""
import math

from cities._common import wash

CITY = {
    "id": "amsterdam",
    "national_of": "NL",
    "title": "Rijksmuseum",
    "places": ["amsterdam-nl"],
    "lat": 52.3600,
    "lon": 4.8852,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("rijks_brick", "#9C4A35", 0.85)
    brick_dk = kit.mat("rijks_brick_dk", "#7E3A2B", 0.85)
    stone = kit.mat("rijks_stone", "#E3D7BE", 0.75)
    slate = kit.mat("rijks_slate", "#4A4E55", 0.55)
    glass = kit.mat("rijks_skylight", "#7FA6B4", 0.2)
    gold = M.gold
    kit.set_walls(["#5E3A2F", "#7B4936", "#3F3B3C", "#8C5B45", "#EFE9DE"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("museumplein", (0, -9.0, 0), (52, 18, 0.06), M.grass, base=True)
    kit.box("passage_path", (0, -6.0, 0.06), (6.0, 24, 0.03), kit.mat("klinkers", "#9A6E5A"), base=True)
    kit.box("pool_rim", (-12.0, -10.0, 0.06), (16.0, 4.2, 0.3), stone, base=True)
    kit.box("pool", (-12.0, -10.0, 0.36), (15.2, 3.4, 0.06), M.water, base=True)

    museum(kit, 0.0, 9.0, brick, brick_dk, stone, slate, glass, gold)
    wash(kit, (0.0, 9.0, 0.0), 22.0, 18.0, energy=0.9)

    for x, y in [(-23, -15), (-17, -4), (-23, -3), (10, -15), (16, -4), (23, -14), (23, -3)]:
        kit.tree(x, y, rnd.uniform(0.95, 1.2))
    for x, y, yaw in [(-0.8, -12.0, math.pi / 2), (1.0, -7.5, -math.pi / 2), (-1.2, -2.5, math.pi / 2),
                      (6.5, -15.6, 0.1), (-6.0, -15.6, -0.2), (14.0, -15.6, 0.3)]:
        bike(kit, x, y, yaw)
    for p in [(-14, -16.5), (4, -16.5), (18, -16.5), (-4, -4), (4, -4)]:
        kit.lamp(*p, height=4.2)
    kit.vehicle(-10, -21.2, 0, "#2F6FC8", "tram")
    kit.vehicle(12, -23.8, math.pi, "#E8E4DA", "car")


def museum(kit, x, y, brick, dk, stone, slate, glass, gold):
    e = kit.empty("Rijksmuseum", (x, y, 0))
    D = 12.0
    front = -D / 2
    # wings: brick with stone bands, dark mansard roofs with skylights
    for sx in (-1, 1):
        wx = sx * 15.0
        kit.box("wing", (wx, 0, 0), (17.0, D, 9.0), brick, e, base=True)
        for z in (3.0, 6.2):
            kit.box("wing_band", (wx, front - 0.02, z), (17.0, 0.12, 0.35), stone, e, base=True)
        kit.box("wing_cornice", (wx, 0, 9.0), (17.4, D + 0.4, 0.45), stone, e, base=True)
        kit.prism("wing_mansard", [(wx - 8.6, -D / 2 - 0.1), (wx + 8.6, -D / 2 - 0.1), (wx + 8.6, D / 2 + 0.1),
                                   (wx - 8.6, D / 2 + 0.1)], 3.0, slate, z=9.45, parent=e, top_scale=0.78)
        for k in range(4):
            kit.box("skylight", (wx - 6.0 + k * 4.0, -D / 2 + 1.6, 11.0), (3.2, 0.12, 1.6), glass, e,
                    rot=(math.radians(-38), 0, 0), base=True)
        for k in range(5):  # tall windows and the painted panels between them
            px = wx - 6.8 + k * 3.4
            kit.opening("wing_win", (px, front + 0.25, 3.4), 1.1, 2.6, 0.35, kit.M.window_glow, e, pointed=False)
            kit.box("panel", (px + 1.7 if k < 4 else px, front - 0.03, 6.6), (1.4, 0.06, 1.6), stone, e, base=True)
        for k in range(3):
            kit.box("wing_dormer", (wx - 5.0 + k * 5.0, front + 1.5, 10.6), (0.9, 0.9, 1.2), slate, e, base=True)
    # towers
    for sx in (-1, 1):
        tx = sx * 7.2
        kit.box("tower", (tx, front + 2.0, 0), (5.0, 5.2, 17.5), brick, e, base=True)
        for z in (3.0, 6.2, 9.6, 13.2):
            kit.box("tower_band", (tx, front + 2.0, z), (5.12, 5.32, 0.3), stone, e, base=True)
        for k in (-1, 1):  # quoins
            kit.box("quoin", (tx + k * 2.45, front - 0.62, 0), (0.25, 0.25, 17.5), stone, e, base=True)
        for z0, h in ((3.6, 2.2), (7.0, 2.2), (10.4, 2.4), (14.0, 2.4)):
            for k in (-0.8, 0.8):
                kit.opening("tower_win", (tx + k, front - 0.45, z0), 0.6, h, 0.3, kit.M.window_glow, e, pointed=False)
        kit.box("tower_cornice", (tx, front + 2.0, 17.5), (5.5, 5.7, 0.5), stone, e, base=True)
        kit.box("tower_gallery", (tx, front + 2.0, 18.0), (5.2, 5.4, 0.6), stone, e, base=True)
        # steep truncated slate roof, dormers, gilded finials
        kit.prism("tower_roof", [(tx - 2.5, front - 0.6), (tx + 2.5, front - 0.6), (tx + 2.5, front + 4.4),
                                 (tx - 2.5, front + 4.4)], 7.0, slate, z=18.6, parent=e, top_scale=0.32)
        for z, w in ((20.4, 0.8), (23.0, 0.55)):
            kit.box("tower_dormer", (tx, front + 0.05 + (z - 18.6) * 0.34, z), (w, 0.7, w * 1.2), slate, e, base=True)
            kit.box("tower_dormer_win", (tx, front - 0.32 + (z - 18.6) * 0.34, z + 0.15), (w * 0.5, 0.06, w * 0.6),
                    kit.M.window_glow, e, base=True)
        kit.box("tower_crest", (tx, front + 1.9, 25.6), (1.6, 1.6, 0.35), stone, e, base=True)
        for k in (-0.6, 0.6):
            kit.cyl("finial", (tx + k, front + 1.9, 27.0), 0.06, 2.6, gold, 6, e)
            kit.ico("finial_ball", (tx + k, front + 1.9, 28.2), 0.14, gold, e)
    # central block over the passage
    C = 9.4
    cf = -0.4 - (D + 0.8) / 2  # the centre block's front face
    kit.box("centre", (0, -0.4, 0), (C, D + 0.8, 13.6), brick, e, base=True)
    for z in (6.4, 9.8):
        kit.box("centre_band", (0, -0.4, z), (C + 0.1, D + 0.9, 0.35), stone, e, base=True)
    # the passage: one big round arch and two smaller ones
    kit.opening("passage", (0, cf + 0.2, 0), 4.0, 5.6, 0.4, kit.M.dark, e, pointed=False)
    kit.arch("passage_arch", (0, cf - 0.15, 3.6), 4.0, 0.45, 0.4, stone, e, segs=14)
    for k in (-1, 1):
        kit.opening("side_passage", (k * 3.4, cf + 0.2, 0), 1.6, 3.6, 0.4, kit.M.dark, e, pointed=False)
        kit.arch("side_arch", (k * 3.4, cf - 0.15, 2.8), 1.6, 0.3, 0.4, stone, e, segs=10)
        kit.box("pier_stone", (k * 2.35, cf - 0.1, 0), (0.6, 0.5, 6.4), stone, e, base=True)
    # upper floor: big arched windows with stone frames, statues on the parapet
    for k in (-1, 0, 1):
        kit.opening("hall_win", (k * 2.8, cf + 0.2, 7.0), 1.7, 2.6, 0.35, kit.M.window_glow, e, pointed=False)
        kit.arch("hall_win_arch", (k * 2.8, cf - 0.12, 8.75), 1.7, 0.25, 0.3, stone, e, segs=10)
    kit.box("banner_field", (0, cf - 0.04, 10.4), (3.2, 0.1, 2.8), stone, e, base=True)
    kit.box("centre_cornice", (0, -0.4, 13.6), (C + 0.6, D + 1.4, 0.5), stone, e, base=True)
    for k in range(5):
        kit.box("statue", (-3.6 + k * 1.8, cf + 0.3, 14.1), (0.45, 0.45, 1.3), stone, e, base=True)
    kit.box("centre_parapet", (0, cf + 0.3, 14.1), (C, 0.5, 0.7), stone, e, base=True)
    # slate roof with a ridge running back, a gabled dormer front and a lantern
    kit.gable("centre_roof", (0, 0.6, 14.1), C - 0.2, D - 1.2, 5.0, slate, e, rot=(0, 0, math.pi / 2))
    kit.box("centre_skylight", (0, front + 3.0, 15.9), (4.2, 0.12, 1.6), kit.mat("rijks_skylight", "#7FA6B4", 0.2), e,
            rot=(math.radians(-40), 0, 0), base=True)
    for k in (-1, 0, 1):
        kit.box("centre_dormer", (k * 2.8, front + 1.6, 14.8), (0.7, 0.7, 0.9), slate, e, base=True)
    kit.cyl("roof_spire", (0, 0.6, 20.2), 0.08, 2.6, gold, 6, e)


def bike(kit, x, y, yaw):
    e = kit.empty("bike", (x, y, 0.06), (0, 0, yaw))
    frame = kit.mat("bike_black", "#1E1F22", 0.5)
    for wx in (-0.55, 0.55):
        kit.cyl("wheel", (wx, 0, 0.45), 0.42, 0.06, frame, 12, e, (math.pi / 2, 0, 0))
    kit.beam("frame", (-0.55, 0, 0.45), (0.3, 0, 0.95), 0.06, frame, e)
    kit.box("bar", (0.4, 0, 0.95), (0.08, 0.5, 0.08), frame, e, base=True)
    kit.box("seat", (-0.25, 0, 0.95), (0.3, 0.15, 0.08), frame, e, base=True)


def houseboat(kit, x, y, colour):
    hull = kit.mat(f"houseboat_{colour}", colour, 0.6)
    kit.box("hb_hull", (x, y, 0), (10, 2.8, 0.8), kit.M.dark, base=True)
    kit.box("hb_cabin", (x, y, 0.8), (8.6, 2.5, 1.8), hull, base=True)
    kit.box("hb_windows", (x, y - 1.27, 1.2), (7.6, 0.06, 0.8), kit.M.window_glow, base=True)
    kit.box("hb_roof", (x, y, 2.6), (9.0, 2.8, 0.2), kit.M.dark, base=True)
    for k in range(3):
        kit.ico("plant", (x - 3 + k * 3, y, 2.95), 0.4, kit.M.leaves[k], squash=0.8)
