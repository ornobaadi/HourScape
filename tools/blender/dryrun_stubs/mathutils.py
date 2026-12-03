import math
class _Q:
    def to_euler(self): return (0.0, 0.0, 0.0)
class Vector:
    def __init__(self, v): self.v = tuple(float(x) for x in v); assert len(self.v) == 3, v
    def __iter__(self): return iter(self.v)
    def __getitem__(self, i): return self.v[i]
    def __len__(self): return 3
    def __add__(self, o): return Vector(a + b for a, b in zip(self.v, o))
    __radd__ = __add__
    def __sub__(self, o): return Vector(a - b for a, b in zip(self.v, o))
    def __rsub__(self, o): return Vector(b - a for a, b in zip(self.v, o))
    def __mul__(self, k): return Vector(a * k for a in self.v)
    __rmul__ = __mul__
    def __truediv__(self, k): return Vector(a / k for a in self.v)
    def __neg__(self): return Vector(-a for a in self.v)
    @property
    def length(self): return math.sqrt(sum(a * a for a in self.v))
    def normalized(self):
        l = self.length; assert l > 1e-9, "zero-length vector"; return self / l
    def to_track_quat(self, *a): return _Q()
