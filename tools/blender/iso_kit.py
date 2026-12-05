"""
iso_kit — shared toolkit for building and rendering isometric city scenes.

A city file (tools/blender/cities/<id>.py) only describes its landmark and
surroundings using these helpers; lighting, sky, camera, materials and
rendering are identical for every city, which is what keeps the art
consistent across hundreds of cities.

Keep LOOK_KEYS and solar_position in sync with lib/engine/scene_look.dart and
lib/core/solar/solar.dart.
"""
import math
import random
from datetime import datetime, timedelta, timezone

import bpy  # must come before bmesh when running as the pip `bpy` module
import bmesh  # noqa: E402
from mathutils import Vector

# ---------------------------------------------------------------- constants
MIN_LIGHT_ELEV = 12.0      # artistic floor for the sun's height (degrees)
CAMERA_DIR = Vector((0.62, -1.0, 0.78))  # same view angle for every city
ASSET_KEYS = {             # name: (sun elevation, sun azimuth) for app layers
    "dawn": (5.0, 110.0),
    "day": (50.0, 165.0),
    "dusk": (5.0, 250.0),
    "night": (-25.0, 250.0),
}


# ------------------------------------------------------------------ colour
def hx(h):
    """sRGB hex -> linear RGB tuple (what Blender's colour inputs expect)."""
    h = h.lstrip("#")
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


# elevation: sky_top, sky_bottom, ambient, ambient strength, sun colour, sun strength, night
LOOK_KEYS = [
    (-18, "#0B1030", "#1C2550", "#26305E", 0.55, "#FFFFFF", 0.0, 1.0),
    (-6,  "#1A2456", "#6A5A86", "#4A4C7A", 0.65, "#FFFFFF", 0.0, 1.0),
    (-1,  "#3F4E8C", "#F0A27A", "#8A7A90", 0.75, "#FF8A50", 0.4, 0.6),
    (4,   "#7090C8", "#FFC290", "#B8A8A8", 0.60, "#FFB070", 3.6, 0.12),
    (14,  "#6FA0E0", "#E8EEF2", "#B8C4D8", 0.70, "#FFE8CC", 3.8, 0.0),
    (40,  "#5C9CEB", "#CFE4F8", "#BCCCE4", 0.75, "#FFF6EA", 4.0, 0.0),
]


def look_for(el, morning=False):
    keys = [(k[0], hx(k[1]), hx(k[2]), hx(k[3]), k[4], hx(k[5]), k[6], k[7]) for k in LOOK_KEYS]
    if el <= keys[0][0]:
        out = list(keys[0][1:])
    elif el >= keys[-1][0]:
        out = list(keys[-1][1:])
    else:
        for a, b in zip(keys, keys[1:]):
            if a[0] <= el <= b[0]:
                t = (el - a[0]) / (b[0] - a[0])
                out = [tuple(x + (y - x) * t for x, y in zip(va, vb)) if isinstance(va, tuple)
                       else va + (vb - va) * t for va, vb in zip(a[1:], b[1:])]
                break
    if morning and -8 < el < 15:  # mornings: cooler, pinker than evenings
        k = 0.45 * max(0.0, 1 - abs(el - 3) / 14)
        mix = lambda c, h: tuple(x + (y - x) * k for x, y in zip(c, hx(h)))
        out[0], out[1], out[4] = mix(out[0], "#8A9AD8"), mix(out[1], "#F6B3B8"), mix(out[4], "#FFD2B0")
    return out


# -------------------------------------------------------------------- sun
def solar_position(dt_utc, lat, lon):
    """(elevation°, azimuth° from north clockwise). NOAA-style approximation."""
    jd = dt_utc.timestamp() / 86400.0 + 2440587.5
    n = jd - 2451545.0
    L = (280.460 + 0.9856474 * n) % 360
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = math.radians(L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    eps = math.radians(23.439 - 0.0000004 * n)
    ra = math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))
    dec = math.asin(math.sin(eps) * math.sin(lam))
    gmst = (18.697374558 + 24.06570982441908 * n) % 24
    ha = math.radians(gmst * 15 + lon) - ra
    la = math.radians(lat)
    el = math.asin(math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(ha))
    az = math.atan2(-math.sin(ha) * math.cos(dec),
                    math.sin(dec) * math.cos(la) - math.cos(dec) * math.sin(la) * math.cos(ha))
    return math.degrees(el), math.degrees(az) % 360


def sun_events(day, lat, lon, tz_hours):
    tz = timezone(timedelta(hours=tz_hours))
    start = datetime(day.year, day.month, day.day, tzinfo=tz)
    mins = [start + timedelta(minutes=m) for m in range(24 * 60)]
    els = [solar_position(t.astimezone(timezone.utc), lat, lon)[0] for t in mins]
    up = [i for i, e in enumerate(els) if e >= -0.833]
    noon = max(range(len(els)), key=lambda i: els[i])
    return mins[up[0]], mins[noon], mins[up[-1]]


# -------------------------------------------------------------------- kit
class Kit:
    """One scene. City files call the builder methods; render_city.py drives the rest."""

    def __init__(self, seed=7):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scene = bpy.context.scene
        self.coll = self.scene.collection
        random.seed(seed)
        self.rnd = random
        self.night_emitters, self.night_values, self.night_lights = [], [], []
        self.crowns, self.lamp_spots, self.flood_spots, self.foliage = [], [], [], []   # see _tame_lamps
        self._mat_cache = {}
        M = self.M = type("Palette", (), {})()
        M.marble = self.mat("marble", "#F2EFE8", 0.6)
        M.iron = self.mat("iron", "#1E2024", 0.5)
        M.red = self.mat("red", "#C4161C", 0.7)
        M.stone = self.mat("stone", "#E2DCD0")
        M.plaza = self.mat("plaza", "#CFC3AE")
        M.grass = self.mat("grass", "#6FA857")
        M.dirt = self.mat("dirt", "#8A5A3C")
        M.road = self.mat("road", "#4A4C55")
        M.line = self.mat("line", "#F4F1E6")
        M.water = self.mat("water", "#4F8FC0", 0.15)
        M.trunk = self.mat("trunk", "#6B4A32")
        M.leaves = [self.mat(f"leaf{i}", c) for i, c in enumerate(["#3F8A4A", "#4E9A50", "#2F7A45", "#5BA65A"])]
        M.tank = self.mat("tank", "#1A1A1E", 0.4)
        M.tire = self.mat("tire", "#202020")
        M.dark = self.mat("dark", "#2A2A30")
        M.pole = self.mat("pole", "#3A3D44", 0.5)
        M.bulb = self.mat("bulb", "#FFF2D0", 0.3, "#FFD08A", 12.0, night=True)
        # shared extras for the bespoke cities (no effect on Dhaka)
        M.roof = self.mat("roof", "#5E6572")        # slate / zinc
        M.terracotta = self.mat("terracotta", "#B8613E")
        M.sandstone = self.mat("sandstone", "#D9B98A")
        M.brick = self.mat("brick", "#A4553F")
        M.glass = self.mat("glass_tower", "#8FB3D1", 0.25)
        M.steel = self.mat("steel", "#B9C0C8", 0.4)
        M.gold = self.mat("gold", "#D7A93B", 0.35)
        M.verdigris = self.mat("verdigris", "#6FB5A0", 0.6)
        M.window_glow = self.mat("window_glow", "#3B4A5E", 0.5, "#FFC878", 4.0, night=True)
        M.landmark_glow = self.mat("landmark_glow", "#F6E7C4", 0.5, "#FFD58A", 3.0, night=True)
        M.buildings = [self.building_mat(f"bldg{i}", c) for i, c in enumerate(
            ["#EFE9DE", "#E8D7B8", "#EBC0B5", "#A9D3CC", "#F1DFA0", "#C9D3E0", "#E5E1D6", "#D9B79A"])]

    # ------------------------------------------------------------ materials
    @staticmethod
    def _new_mat(name):
        m = bpy.data.materials.new(name)
        if bpy.app.version < (5, 0, 0):
            m.use_nodes = True
        return m

    def mat(self, name, hexcol, rough=0.85, emit_hex=None, emit_strength=0.0, night=False):
        """Flat colour. night=True makes the emission scale with darkness."""
        key = (name, hexcol)
        if key in self._mat_cache:
            return self._mat_cache[key]
        m = self._new_mat(name)
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*hx(hexcol), 1)
        b.inputs["Roughness"].default_value = rough
        b.inputs["Specular IOR Level"].default_value = 0.15
        if emit_hex:
            b.inputs["Emission Color"].default_value = (*hx(emit_hex), 1)
            b.inputs["Emission Strength"].default_value = emit_strength
            if night:
                self.night_emitters.append((b, emit_strength))
        self._mat_cache[key] = m
        return m

    def building_mat(self, name, wall_hex, pitch=1.7, floor=3.0):
        """Wall + procedural windows (object space, metres) that light up at night."""
        m = self._new_mat(name)
        N, Lk = m.node_tree.nodes, m.node_tree.links
        bsdf = N["Principled BSDF"]
        bsdf.inputs["Roughness"].default_value = 0.9
        bsdf.inputs["Specular IOR Level"].default_value = 0.1

        def M(op, a, b=None):
            n = N.new("ShaderNodeMath")
            n.operation = op
            for i, v in enumerate((a, b)):
                if v is None:
                    continue
                if isinstance(v, (int, float)):
                    n.inputs[i].default_value = v
                else:
                    Lk.new(v, n.inputs[i])
            return n.outputs[0]

        tc, sep = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeSeparateXYZ")
        Lk.new(tc.outputs["Object"], sep.inputs[0])
        hs = M("DIVIDE", M("ADD", sep.outputs["X"], sep.outputs["Y"]), pitch)
        vs = M("DIVIDE", sep.outputs["Z"], floor)
        fh, fv = M("FRACT", hs), M("FRACT", vs)
        mh = M("MULTIPLY", M("GREATER_THAN", fh, 0.28), M("LESS_THAN", fh, 0.78))
        mv = M("MULTIPLY", M("GREATER_THAN", fv, 0.35), M("LESS_THAN", fv, 0.80))
        above = M("GREATER_THAN", sep.outputs["Z"], 2.6)
        geo, sn = N.new("ShaderNodeNewGeometry"), N.new("ShaderNodeSeparateXYZ")
        Lk.new(geo.outputs["Normal"], sn.inputs[0])
        side = M("LESS_THAN", M("ABSOLUTE", sn.outputs["Z"]), 0.5)
        win = M("MULTIPLY", M("MULTIPLY", mh, mv), M("MULTIPLY", above, side))
        comb = N.new("ShaderNodeCombineXYZ")
        Lk.new(M("FLOOR", hs), comb.inputs[0])
        Lk.new(M("FLOOR", vs), comb.inputs[1])
        oi = N.new("ShaderNodeObjectInfo")
        Lk.new(M("MULTIPLY", oi.outputs["Random"], 100.0), comb.inputs[2])
        wn = N.new("ShaderNodeTexWhiteNoise")
        wn.noise_dimensions = "3D"
        Lk.new(comb.outputs[0], wn.inputs["Vector"])
        lit = M("GREATER_THAN", wn.outputs["Value"], 0.58)
        night = N.new("ShaderNodeValue")
        night.outputs[0].default_value = 0.0
        self.night_values.append(night)
        strength = M("MULTIPLY", M("MULTIPLY", M("MULTIPLY", win, lit), night.outputs[0]), 5.0)
        mix = N.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        Lk.new(win, mix.inputs[0])
        mix.inputs[6].default_value = (*hx(wall_hex), 1)
        mix.inputs[7].default_value = (*hx("#3B4A5E"), 1)
        Lk.new(mix.outputs[2], bsdf.inputs["Base Color"])
        bsdf.inputs["Emission Color"].default_value = (*hx("#FFC878"), 1)
        Lk.new(strength, bsdf.inputs["Emission Strength"])
        return m

    # -------------------------------------------------------------- geometry
    def _obj(self, name, bm, material, parent, loc, rot):
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        for p in me.polygons:
            p.use_smooth = False
        if material:
            me.materials.append(material)
        ob = bpy.data.objects.new(name, me)
        self.coll.objects.link(ob)
        if material is not None and (material in getattr(self.M, "leaves", ())
                                     or material is getattr(self.M, "grass", None)):
            self.foliage.append(ob)   # floodlights skip it; see _tame_lamps
        ob.location, ob.rotation_euler = loc, rot
        if parent:
            ob.parent = parent
        return ob

    def empty(self, name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, scale=1.0):
        e = bpy.data.objects.new(name, None)
        self.coll.objects.link(e)
        e.location, e.rotation_euler, e.scale = loc, rot, (scale,) * 3
        if parent:
            e.parent = parent
        return e

    def box(self, name, center, size, material, parent=None, rot=(0, 0, 0), base=False):
        """Box in real metres. base=True puts the origin on the bottom face."""
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
        if base:
            bmesh.ops.translate(bm, vec=Vector((0, 0, size[2] / 2)), verts=bm.verts)
        return self._obj(name, bm, material, parent, center, rot)

    def cyl(self, name, loc, r, depth, material, segs=12, parent=None, rot=(0, 0, 0), r2=None):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                              radius1=r, radius2=r if r2 is None else r2, depth=depth)
        return self._obj(name, bm, material, parent, loc, rot)

    def ico(self, name, loc, r, material, parent=None, squash=1.0):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        bmesh.ops.scale(bm, vec=Vector((1, 1, squash)), verts=bm.verts)
        return self._obj(name, bm, material, parent, loc, (0, 0, self.rnd.uniform(0, 6.28)))

    # ------------------------------------------------ landmark primitives
    # Added for the bespoke cities. None of these touch the random stream,
    # so existing city files (Dhaka) render exactly as before.
    def mesh(self, name, verts, faces, material, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
        """Raw mesh from vertex tuples and face index lists."""
        bm = bmesh.new()
        vs = [bm.verts.new(v) for v in verts]
        for f in faces:
            try:
                bm.faces.new([vs[i] for i in f])
            except ValueError:  # duplicate face
                pass
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return self._obj(name, bm, material, parent, loc, rot)

    def lathe(self, name, profile, material, segs=16, loc=(0, 0, 0), parent=None, rot=(0, 0, 0),
              sx=1.0, sy=1.0, caps=True):
        """Surface of revolution around Z. profile = [(radius, z), ...] bottom to top.
        A radius of 0 closes the end to a point; otherwise ends are capped.
        sx/sy squash the plan (ellipses)."""
        verts, faces, rings = [], [], []
        for r, z in profile:
            if r <= 1e-6:
                rings.append([len(verts)])
                verts.append((0, 0, z))
            else:
                ring = []
                for i in range(segs):
                    a = 2 * math.pi * i / segs
                    ring.append(len(verts))
                    verts.append((math.cos(a) * r * sx, math.sin(a) * r * sy, z))
                rings.append(ring)
        for a, b in zip(rings, rings[1:]):
            if len(a) == 1 and len(b) == 1:
                continue
            if len(a) == 1:
                faces += [[a[0], b[i], b[(i + 1) % segs]] for i in range(segs)]
            elif len(b) == 1:
                faces += [[a[i], a[(i + 1) % segs], b[0]] for i in range(segs)]
            else:
                faces += [[a[i], a[(i + 1) % segs], b[(i + 1) % segs], b[i]] for i in range(segs)]
        if caps and len(rings[0]) > 1:
            faces.append(list(reversed(rings[0])))
        if caps and len(rings[-1]) > 1:
            faces.append(list(rings[-1]))
        return self.mesh(name, verts, faces, material, parent, loc, rot)

    def opening(self, name, center, width, height, depth, material, parent=None, rot=(0, 0, 0),
                pointed=True, segs=8):
        """A doorway/window shape (rectangle with a pointed or round head) as a
        solid, standing on center and extruded `depth` towards -Y. Use a dark
        or glowing material and push it slightly into a wall to fake a recess."""
        r = width / 2
        head = width * math.sin(math.pi / 3) if pointed else r
        spring = max(0.0, height - head)
        pts = [(-r, 0.0), (r, 0.0), (r, spring)]  # counter-clockwise, head runs right -> left
        if pointed:  # each half is an arc of radius = width centred on the opposite springing
            half = max(2, segs // 2)
            for i in range(1, half + 1):
                th = math.radians(60) * i / half
                pts.append((-r + width * math.cos(th), spring + width * math.sin(th)))
            for i in range(half - 1, 0, -1):
                th = math.radians(60) * i / half
                pts.append((r - width * math.cos(th), spring + width * math.sin(th)))
        else:
            for i in range(1, segs):
                a = math.pi * i / segs
                pts.append((r * math.cos(a), spring + r * math.sin(a)))
        pts.append((-r, spring))
        holder = self.empty(name, center, rot, parent)
        return self.prism(name, pts, depth, material, parent=holder, rot=(math.pi / 2, 0, 0))

    def sphere_patch(self, name, a, b, c, radius, material, n=8, thickness=0.25, bulge=1.0, parent=None):
        """Spherical triangle through points a, b, c on a sphere of `radius`
        (how the Sydney Opera House shells were geometrically defined).
        The sphere centre is put on the side opposite the normal (b-a)x(c-a)
        times `bulge` (+1/-1), so the patch bulges along that normal."""
        A, B, C = Vector(a), Vector(b), Vector(c)
        ab, ac = B - A, C - A
        nrm = Vector((ab[1] * ac[2] - ab[2] * ac[1], ab[2] * ac[0] - ab[0] * ac[2], ab[0] * ac[1] - ab[1] * ac[0]))
        # circumcentre of the triangle
        a2, b2 = sum(x * x for x in ab), sum(x * x for x in ac)
        abxac = nrm
        n2 = sum(x * x for x in abxac)
        t1 = Vector((abxac[1] * ab[2] - abxac[2] * ab[1], abxac[2] * ab[0] - abxac[0] * ab[2], abxac[0] * ab[1] - abxac[1] * ab[0]))
        t2 = Vector((ac[1] * abxac[2] - ac[2] * abxac[1], ac[2] * abxac[0] - ac[0] * abxac[2], ac[0] * abxac[1] - ac[1] * abxac[0]))
        cc = A + (t2 * a2 + t1 * b2) / (2 * n2)
        rc = (A - cc).length
        h = math.sqrt(max(radius * radius - rc * rc, 0.0))
        O = cc - nrm.normalized() * h * bulge
        da, db, dc = A - O, B - O, C - O
        verts, idx = [], {}
        for i in range(n + 1):
            for j in range(n + 1 - i):
                k = n - i - j
                d = (da * i + db * j + dc * k) / n
                idx[(i, j)] = len(verts)
                verts.append(tuple(O + d.normalized() * radius))
        faces = []
        for i in range(n):
            for j in range(n - i):
                faces.append([idx[(i, j)], idx[(i + 1, j)], idx[(i, j + 1)]])
                if j < n - i - 1:
                    faces.append([idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]])
        ob = self.mesh(name, verts, faces, material, parent)
        if thickness:
            mod = ob.modifiers.new("solid", "SOLIDIFY")
            mod.thickness = thickness
        return ob

    def stone_pine(self, x, y, s=1.0):
        """Mediterranean umbrella pine: tall bare trunk, flat wide canopy."""
        h = 5.5 * s
        self.beam("pine_trunk", (x, y, 0), (x + 0.4 * s, y, h), 0.3 * s, self.M.trunk)
        self.ico("pine_top", (x + 0.4 * s, y, h + 0.5 * s), 2.6 * s, self.M.leaves[2], squash=0.38)

    def boat(self, x, y, yaw, length=6.0, colour="#F4F1E6", cabin=True):
        e = self.empty("boat", (x, y, -0.1), (0, 0, yaw))
        hull = self.mat(f"hull_{colour}", colour, 0.5)
        L, W = length, length * 0.32
        self.prism("hull", [(-L / 2, -W / 2), (L * 0.3, -W / 2), (L / 2, 0), (L * 0.3, W / 2), (-L / 2, W / 2)],
                   0.7, hull, parent=e)
        if cabin:
            self.box("cabin", (-L * 0.1, 0, 0.7), (L * 0.35, W * 0.7, 0.8), self.M.window_glow, e, base=True)
            self.box("cabin_roof", (-L * 0.1, 0, 1.5), (L * 0.4, W * 0.8, 0.12), hull, e, base=True)
        return e

    def dome(self, name, loc, r, material, h=None, segs=20, parent=None, steps=6):
        """Hemisphere (or a squashed/stretched one when h is given) sitting on loc."""
        h = r if h is None else h
        prof = [(r * math.cos(math.pi / 2 * i / steps), h * math.sin(math.pi / 2 * i / steps))
                for i in range(steps + 1)]
        prof[-1] = (0, h)
        return self.lathe(name, prof, material, segs, loc, parent)

    def onion(self, name, loc, r, h, material, segs=16, parent=None):
        """Onion dome: bulges past its base, then narrows to a point."""
        prof = [(r * 0.78, 0), (r * 1.0, h * 0.18), (r * 1.06, h * 0.32), (r * 0.95, h * 0.48),
                (r * 0.7, h * 0.62), (r * 0.4, h * 0.76), (r * 0.16, h * 0.88), (0, h)]
        return self.lathe(name, prof, material, segs, loc, parent)

    def beam(self, name, p0, p1, w, material, parent=None, d=None):
        """Square-section bar between two points (lattice members, cables, struts)."""
        p0, p1 = Vector(p0), Vector(p1)
        v = p1 - p0
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=Vector((w, d if d else w, v.length)), verts=bm.verts)
        rot = v.normalized().to_track_quat("Z", "Y").to_euler()
        return self._obj(name, bm, material, parent, (p0 + p1) / 2, rot)

    def prism(self, name, pts, h, material, z=0.0, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), top_scale=1.0):
        """Extrude a 2D polygon [(x, y), ...] (counter-clockwise) up by h.
        top_scale < 1 tapers the top towards the polygon's centroid."""
        n = len(pts)
        cx, cy = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
        verts = [(x, y, z) for x, y in pts]
        verts += [(cx + (x - cx) * top_scale, cy + (y - cy) * top_scale, z + h) for x, y in pts]
        faces = [list(reversed(range(n))), list(range(n, 2 * n))]
        faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
        return self.mesh(name, verts, faces, material, parent, loc, rot)

    def gable(self, name, center, w, d, h, material, parent=None, rot=(0, 0, 0)):
        """Pitched roof: ridge along X, sitting on center (bottom)."""
        x, y = w / 2, d / 2
        verts = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, 0, h), (x, 0, h)]
        faces = [[0, 1, 5, 4], [2, 3, 4, 5], [0, 4, 3], [1, 2, 5], [3, 2, 1, 0]]
        return self.mesh(name, verts, faces, material, parent, center, rot)

    def arch(self, name, center, span, thick, depth, material, parent=None, rot=(0, 0, 0), segs=10,
             pointed=False):
        """Arch band (semicircular, or pointed/Gothic) springing at center z.
        Opening width = span; band thickness = thick; wall depth along Y = depth."""
        r_in, r_out = span / 2, span / 2 + thick
        verts, faces = [], []
        def pointed_pt(R, u):
            # equilateral Gothic arch: left half is an arc centred at +span/2
            v = u / 0.5 if u <= 0.5 else (1 - u) / 0.5
            apex = math.acos(-(span / 2) / R)
            th = math.pi + (apex - math.pi) * v
            x, z = span / 2 + R * math.cos(th), R * math.sin(th)
            return (x if u <= 0.5 else -x), z

        for i in range(segs + 1):
            a = math.pi * i / segs
            if pointed:
                (xi, zi), (xo, zo) = pointed_pt(span, i / segs), pointed_pt(span + thick, i / segs)
            else:
                xi, zi = -math.cos(a) * r_in, math.sin(a) * r_in
                xo, zo = -math.cos(a) * r_out, math.sin(a) * r_out
            for yy in (-depth / 2, depth / 2):
                verts += [(xi, yy, zi), (xo, yy, zo)]
        for i in range(segs):
            a, b = i * 4, (i + 1) * 4
            # a+0 inner front, a+1 outer front, a+2 inner back, a+3 outer back
            faces += [[a, b, b + 1, a + 1], [a + 2, a + 3, b + 3, b + 2],
                      [a, a + 2, b + 2, b], [a + 1, b + 1, b + 3, a + 3]]
        faces += [[0, 1, 3, 2], [segs * 4, segs * 4 + 2, segs * 4 + 3, segs * 4 + 1]]
        return self.mesh(name, verts, faces, material, parent, center, rot)

    def shell(self, name, loc, r, material, cut=0.0, segs=18, rings=8, parent=None, rot=(0, 0, 0),
              sx=1.0, sy=1.0, sz=1.0, part=0.5):
        """Spherical cap/segment: the slice of a sphere above z = cut*r, kept only
        for the front `part` of the sphere around -Y (0.5 = half). Used for
        sail-like shells (Sydney) and stadium bowls."""
        verts, faces = [], []
        lon0, lon1 = -math.pi * part, math.pi * part
        z0 = math.asin(max(-1.0, min(1.0, cut)))
        grid = []
        for j in range(rings + 1):
            lat = z0 + (math.pi / 2 - z0) * j / rings
            row = []
            for i in range(segs + 1):
                lo = lon0 + (lon1 - lon0) * i / segs - math.pi / 2
                row.append(len(verts))
                verts.append((math.cos(lat) * math.cos(lo) * r * sx, math.cos(lat) * math.sin(lo) * r * sy,
                              (math.sin(lat) - math.sin(z0)) * r * sz))
            grid.append(row)
        for j in range(rings):
            for i in range(segs):
                faces.append([grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]])
        ob = self.mesh(name, verts, faces, material, parent, loc, rot)
        mod = ob.modifiers.new("solid", "SOLIDIFY")
        mod.thickness = r * 0.04
        return ob

    def palm(self, x, y, s=1.0, lean=0.12):
        """Palm tree: tall thin trunk, drooping frond blades."""
        h = 6.5 * s
        top = Vector((x + lean * h, y, h))
        self.beam("palm_trunk", (x, y, 0), top, 0.32 * s, self.M.trunk)
        self.crowns.append((Vector(tuple(top)), 2.4 * s))
        frond = self.M.leaves[2]
        for i in range(7):
            a = 2 * math.pi * i / 7 + 0.3
            tip = top + Vector((math.cos(a) * 2.6 * s, math.sin(a) * 2.6 * s, -1.1 * s))
            mid = top + Vector((math.cos(a) * 1.3 * s, math.sin(a) * 1.3 * s, 0.35 * s))
            self.beam("frond", top, mid, 0.55 * s, frond, d=0.12 * s)
            self.beam("frond", mid, tip, 0.45 * s, frond, d=0.1 * s)

    def conifer(self, x, y, s=1.0):
        self.cyl("trunk", (x, y, 0.6 * s), 0.18 * s, 1.2 * s, self.M.trunk, segs=6)
        self.cyl("cone", (x, y, 1.2 * s + 2.2 * s), 1.4 * s, 4.4 * s, self.M.leaves[2], segs=8, r2=0.0)
        self.crowns.append((Vector((x, y, 2.6 * s)), 1.3 * s))

    def vehicle(self, x, y, yaw, colour, kind="car", top=None, roof=None, z=0.0):
        """car | taxi | bus | doubledecker | tram | van. Faces +X before yaw."""
        L, W, H = {"car": (4.2, 1.8, 1.0), "taxi": (4.4, 1.8, 1.0), "van": (4.8, 2.0, 1.8),
                   "bus": (11.0, 2.5, 2.6), "doubledecker": (10.0, 2.5, 3.9),
                   "tram": (14.0, 2.4, 2.8)}[kind]
        e = self.empty(kind, (x, y, 0.06 + z), (0, 0, yaw))
        body = self.mat(f"veh_{colour}", colour, 0.45)
        glass = self.mat("glass", "#2C3A4E", 0.2)
        self.box("body", (0, 0, 0.35), (L, W, H), body, e, base=True)
        if kind in ("car", "taxi"):
            self.box("cabin", (-0.2, 0, 0.35 + H), (L * 0.55, W * 0.92, 0.7), glass, e, base=True)
            roof_mat = self.mat(f"veh_{roof}", roof, 0.45) if roof else body
            self.box("roof", (-0.2, 0, 0.35 + H + 0.62), (L * 0.5, W * 0.9, 0.12), roof_mat, e, base=True)
            if top:
                self.box("sign", (-0.2, 0, 0.35 + H + 0.74), (0.6, 0.35, 0.25),
                         self.mat(f"veh_{top}", top, 0.5), e, base=True)
        else:
            rows = [0.35 + H * 0.55] if kind != "doubledecker" else [0.35 + H * 0.3, 0.35 + H * 0.75]
            for z in rows:
                self.box("windows", (0, 0, z), (L * 0.94, W + 0.04, 0.6), glass, e, base=True)
        for wx in ((-L * 0.32, L * 0.32) if L < 6 else (-L * 0.38, L * 0.3)):
            for wy in (-W / 2, W / 2):
                self.cyl("wheel", (wx, wy, 0.38), 0.38, 0.25, self.M.tire, 10, e, (math.pi / 2, 0, 0))
        return e

    def water(self, x, y, w, d, z=0.0):
        return self.box("water", (x, y, z), (w, d, 0.06), self.M.water, base=True)

    def set_walls(self, hexes):
        """Replace the building wall palette for this city (keeps windows/night glow)."""
        self.M.buildings = [self.building_mat(f"wall_{h}", h) for h in hexes]

    # --------------------------------------------------------- set dressing
    def diorama(self, size=52.0, thickness=3.0):
        M = self.M
        # the soil skirt never takes floodlight: low floods outside the tile
        # otherwise paint orange half-discs on its sides (see _tame_lamps)
        self.foliage.append(self.box("dirt", (0, 0, -0.2 - thickness), (size, size, thickness), M.dirt, base=True))
        self.box("grass", (0, 0, -0.2), (size, size, 0.2), M.grass, base=True)

    def road(self, y, width, length, dash_every=5.0):
        self.box("road", (0, y, 0), (length, width, 0.06), self.M.road, base=True)
        x = -length / 2 + 2
        while x < length / 2 - 1:
            self.box("dash", (x, y, 0.06), (2.2, 0.25, 0.02), self.M.line, base=True)
            x += dash_every

    def building(self, x, y, w, d, h, rooftop_tank=0.7, stair_room=0.5):
        m = self.rnd.choice(self.M.buildings)
        b = self.box("bldg", (x, y, 0), (w, d, h), m, base=True)
        if self.rnd.random() < rooftop_tank:
            self.cyl("tank", (x + self.rnd.uniform(-w / 4, w / 4), y + self.rnd.uniform(-d / 4, d / 4), h + 0.55),
                     0.55, 1.1, self.M.tank, segs=10)
        if self.rnd.random() < stair_room:
            self.box("stair_room", (x - w / 4, y + d / 4, h), (2.0, 2.0, 2.4), m, base=True)
        self.box("parapet", (x, y, h), (w + 0.15, d + 0.15, 0.35), m, base=True)
        return b

    def building_row(self, x0, x1, y, depth, h_range, gap=0.6, w_range=(5, 7.5), **kw):
        x = x0
        while x < x1 - 0.5:
            w = min(self.rnd.uniform(*w_range), x1 - x)
            self.building(x + w / 2, y, w - gap, depth, self.rnd.uniform(*h_range), **kw)
            x += w

    def roofed(self, x, y, w, d, h, roof="gable", roof_h=None, roof_mat=None, rot_z=0.0):
        """Building with a pitched (gable), mansard or hipped roof instead of a flat top.
        Uses its own random draws, so call it only from new city files."""
        m = self.rnd.choice(self.M.buildings)
        self.box("bldg", (x, y, 0), (w, d, h), m, base=True, rot=(0, 0, rot_z))
        rm = roof_mat or self.M.roof
        rh = roof_h if roof_h is not None else min(w, d) * 0.45
        if roof == "gable":
            self.gable("roof", (x, y, h), w + 0.3, d + 0.3, rh, rm, rot=(0, 0, rot_z))
        elif roof == "mansard":
            self.prism("roof", [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)],
                       rh, rm, loc=(x, y, h), rot=(0, 0, rot_z), top_scale=0.72)
        elif roof == "hip":
            self.prism("roof", [(-w / 2 - 0.2, -d / 2 - 0.2), (w / 2 + 0.2, -d / 2 - 0.2),
                                (w / 2 + 0.2, d / 2 + 0.2), (-w / 2 - 0.2, d / 2 + 0.2)],
                       rh, rm, loc=(x, y, h), rot=(0, 0, rot_z), top_scale=0.25)
        return m

    def roofed_row(self, x0, x1, y, depth, h_range, roof="gable", w_range=(4, 6), gap=0.3, **kw):
        x = x0
        while x < x1 - 0.5:
            w = min(self.rnd.uniform(*w_range), x1 - x)
            self.roofed(x + w / 2, y, w - gap, depth, self.rnd.uniform(*h_range), roof, **kw)
            x += w

    def tree(self, x, y, s=1.0):
        h = 2.2 * s
        self.cyl("trunk", (x, y, h / 2), 0.22 * s, h, self.M.trunk, segs=6)
        r = self.rnd.uniform(1.6, 2.2) * s
        self.ico("leaves", (x, y, h + 1.2 * s), r, self.rnd.choice(self.M.leaves), squash=1.1)
        self.crowns.append((Vector((x, y, h + 1.2 * s)), r * 1.1))

    def lamp(self, x, y, height=5.0, energy=500.0):
        self.cyl("pole", (x, y, height / 2), 0.1, height, self.M.pole, segs=8)
        self.ico("bulb", (x, y, height + 0.2), 0.35, self.M.bulb)
        ld = bpy.data.lights.new("lamp", "POINT")
        ld.color, ld.shadow_soft_size = hx("#FFC880"), 0.3
        lo = bpy.data.objects.new("lamp", ld)
        lo.location = (x, y, height - 0.2)
        self.coll.objects.link(lo)
        self.night_lights.append((ld, energy))
        self.lamp_spots.append((ld, Vector(lo.location)))

    def _tame_lamps(self):
        """Lights near tree crowns burn the leaves bright green at night.
        Street lamps touching a crown are dimmed by how deep they sit;
        floodlights don't light foliage at all."""
        dim = {}
        for ld, p in self.lamp_spots:
            gap = min(((p - c).length - r for c, r in self.crowns), default=99.0)
            if gap < 1.8:
                dim[id(ld)] = max(0.12, ((max(gap, -1.0) + 1.0) / 2.8) ** 2)
        self.night_lights = [(ld, base * dim.get(id(ld), 1.0)) for ld, base in self.night_lights]
        # Floodlights skip foliage, grass and the soil skirt (Cycles light
        # linking): a beam aimed at a landmark otherwise blows out every tree
        # crown it passes and leaves neon-green pools on the lawns.
        if self.flood_spots and self.foliage:
            rx = bpy.data.collections.new("no_foliage")
            for ob in self.foliage:
                rx.objects.link(ob)
            for item in rx.collection_objects:
                item.light_linking.link_state = "EXCLUDE"
            for lo, _ in self.flood_spots:
                lo.light_linking.receiver_collection = rx
        self.lamp_spots, self.flood_spots = [], []

    def floodlight(self, pos, target, energy=14000.0, cone_deg=55):
        ld = bpy.data.lights.new("flood", "SPOT")
        ld.color, ld.spot_size, ld.spot_blend, ld.shadow_soft_size = hx("#FFE2B8"), math.radians(cone_deg), 0.4, 0.4
        lo = bpy.data.objects.new("flood", ld)
        lo.location = pos
        lo.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        self.coll.objects.link(lo)
        self.night_lights.append((ld, energy))
        self.flood_spots.append((lo, Vector(target)))

    # ------------------------------------------------ world, lights, camera
    def setup(self, ortho_scale, target, res=(960, 1200), samples=32, transparent=False):
        self._world(res)
        self._sun_moon()
        cam_d = bpy.data.cameras.new("Cam")
        cam_d.type, cam_d.ortho_scale, cam_d.clip_end = "ORTHO", ortho_scale, 400
        cam = bpy.data.objects.new("Cam", cam_d)
        self.coll.objects.link(cam)
        tgt = Vector(target)
        cam.location = tgt + CAMERA_DIR.normalized() * 150
        cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
        self.scene.camera = cam

        r = self.scene.render
        r.engine = "CYCLES"
        r.resolution_x, r.resolution_y, r.resolution_percentage = res[0], res[1], 100
        r.film_transparent = transparent
        c = self.scene.cycles
        c.device, c.samples, c.use_adaptive_sampling, c.max_bounces = "CPU", samples, True, 4
        c.filter_width = 1.0          # tighter pixel filter: crisp edges (default 1.5 is soft)
        c.adaptive_threshold = 0.005
        c.use_denoising = True
        try:
            c.denoiser = "OPENIMAGEDENOISE"
        except Exception:
            pass
        self.scene.view_settings.view_transform = "Standard"
        self.set_format("PNG", transparent)

    def set_format(self, fmt, transparent):
        s = self.scene.render.image_settings
        try:
            s.file_format = fmt
        except TypeError:
            s.file_format = "PNG"
        s.color_mode = "RGBA" if transparent else "RGB"
        if s.file_format == "WEBP":
            s.quality = 94
        return s.file_format

    def _world(self, res):
        w = bpy.data.worlds.new("Sky")
        self.scene.world = w
        if bpy.app.version < (5, 0, 0):
            w.use_nodes = True
        N, L = w.node_tree.nodes, w.node_tree.links
        for n in list(N):
            N.remove(n)

        def node(t, **props):
            n = N.new(t)
            for k, v in props.items():
                setattr(n, k, v)
            return n

        out, tc, sep = node("ShaderNodeOutputWorld"), node("ShaderNodeTexCoord"), node("ShaderNodeSeparateXYZ")
        L.new(tc.outputs["Window"], sep.inputs[0])
        self._grad = node("ShaderNodeMix", data_type="RGBA")
        L.new(sep.outputs["Y"], self._grad.inputs[0])
        vm = node("ShaderNodeVectorMath", operation="MULTIPLY")
        vm.inputs[1].default_value = (res[0] / res[1], 1, 1)
        L.new(tc.outputs["Window"], vm.inputs[0])
        vor = node("ShaderNodeTexVoronoi", voronoi_dimensions="2D")
        vor.inputs["Scale"].default_value = 70
        L.new(vm.outputs[0], vor.inputs["Vector"])
        star = node("ShaderNodeMath", operation="LESS_THAN")
        star.inputs[1].default_value = 0.035
        L.new(vor.outputs["Distance"], star.inputs[0])
        upper = node("ShaderNodeMath", operation="GREATER_THAN")
        upper.inputs[1].default_value = 0.5
        L.new(sep.outputs["Y"], upper.inputs[0])
        sm = node("ShaderNodeMath", operation="MULTIPLY")
        L.new(star.outputs[0], sm.inputs[0])
        L.new(upper.outputs[0], sm.inputs[1])
        self._stars = node("ShaderNodeMath", operation="MULTIPLY")
        L.new(sm.outputs[0], self._stars.inputs[0])
        add = node("ShaderNodeMix", data_type="RGBA", blend_type="ADD")
        L.new(self._stars.outputs[0], add.inputs[0])
        L.new(self._grad.outputs[2], add.inputs[6])
        add.inputs[7].default_value = (1, 1, 1, 1)
        bg_cam = node("ShaderNodeBackground")
        L.new(add.outputs[2], bg_cam.inputs["Color"])
        self._amb = node("ShaderNodeBackground")
        lp, mix = node("ShaderNodeLightPath"), node("ShaderNodeMixShader")
        L.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
        L.new(self._amb.outputs[0], mix.inputs[1])
        L.new(bg_cam.outputs[0], mix.inputs[2])
        L.new(mix.outputs[0], out.inputs["Surface"])

    def _sun_moon(self):
        self.sun_d = bpy.data.lights.new("Sun", "SUN")
        self.sun_d.angle = math.radians(0.8)
        self.sun_o = bpy.data.objects.new("Sun", self.sun_d)
        self.coll.objects.link(self.sun_o)
        self.moon_d = bpy.data.lights.new("Moon", "SUN")
        self.moon_d.angle, self.moon_d.color = math.radians(1.5), hx("#9DB4FF")
        moon = bpy.data.objects.new("Moon", self.moon_d)
        moon.rotation_euler = Vector((-0.4, -0.6, 0.7)).to_track_quat("Z", "Y").to_euler()
        self.coll.objects.link(moon)

    def apply_sun(self, el, az, north_deg=0.0):
        """Light the scene for a sun at elevation/azimuth (degrees)."""
        sky_top, sky_bot, amb, amb_s, sun_col, sun_s, night = look_for(el, morning=az < 180)
        a = math.radians(az - north_deg)
        e = math.radians(max(el, MIN_LIGHT_ELEV))
        d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
        self.sun_o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        self.sun_d.color, self.sun_d.energy = sun_col, (sun_s if el > -1.5 else 0.0)
        self.moon_d.energy = 0.35 * night
        self._grad.inputs[6].default_value = (*sky_bot, 1)
        self._grad.inputs[7].default_value = (*sky_top, 1)
        self._amb.inputs["Color"].default_value = (*amb, 1)
        self._amb.inputs["Strength"].default_value = amb_s
        self._stars.inputs[1].default_value = max(0.0, night - 0.5) * 2.0
        for n in self.night_values:
            n.outputs[0].default_value = night
        for b, base in self.night_emitters:
            b.inputs["Emission Strength"].default_value = base * night
        if self.lamp_spots or self.flood_spots:
            self._tame_lamps()
        for ld, base in self.night_lights:
            ld.energy = base * night

    def render(self, path):
        self.scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
