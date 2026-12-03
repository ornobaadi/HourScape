STATS = {"verts": 0, "faces": 0}
class _Seq(list):
    def new(self, item):
        if isinstance(item, list):
            ids = [id(v) for v in item]
            if len(set(ids)) != len(ids): raise ValueError("duplicate verts in face")
            STATS["faces"] += 1; self.append(item); return item
        STATS["verts"] += 1; o = object(); self.append(o); return o
class BMesh:
    def __init__(self): self.verts = _Seq(); self.faces = _Seq()
    def to_mesh(self, me): pass
    def free(self): pass
def new(): return BMesh()
class ops:
    @staticmethod
    def create_cube(bm, size=1.0): [bm.verts.new(None) for _ in range(8)]; bm.faces.extend([0]*6)
    @staticmethod
    def create_cone(bm, **k): assert k["segments"] >= 3; [bm.verts.new(None) for _ in range(2*k["segments"])]
    @staticmethod
    def create_icosphere(bm, **k): [bm.verts.new(None) for _ in range(42)]
    @staticmethod
    def scale(bm, vec=None, verts=None): assert len(vec) == 3
    @staticmethod
    def translate(bm, vec=None, verts=None): assert len(vec) == 3
    @staticmethod
    def recalc_face_normals(bm, faces=None): pass
