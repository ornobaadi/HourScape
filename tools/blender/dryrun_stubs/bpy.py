from unittest.mock import MagicMock
import types
OBJECTS = []
class _Inputs(dict):
    def __missing__(self, k): v = MagicMock(); self[k] = v; return v
class _Node(MagicMock): pass
class _Obj:
    def __init__(self, name, data): self.name = name; self.data = data; self.modifiers = MagicMock(); self.light_linking = MagicMock(); self.parent = None; OBJECTS.append(self)
class _Coll:
    def link(self, o): pass
class _Data:
    def __init__(self):
        self.materials = MagicMock(); self.meshes = MagicMock(); self.lights = MagicMock(); self.cameras = MagicMock(); self.worlds = MagicMock(); self.collections = MagicMock()
        self.objects = types.SimpleNamespace(new=lambda name, data: _Obj(name, data))
data = _Data()
app = types.SimpleNamespace(version=(4, 2, 0))
ops = MagicMock()
context = MagicMock()
context.scene.collection.objects = _Coll()
