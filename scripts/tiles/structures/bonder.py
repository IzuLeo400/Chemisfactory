from scripts.tiles.item import Item
from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.exceptions.CustomErrors import StructureManagementError

class Bonder(Structure):
    def __init__(self, io=StructureIO({(0, -1): None, (0, 1): None}, {(1, 0): None}), animation=None, rotation=0):
        super().__init__("bonder", io=io, animation=animation, build_speed=10, build_difficulty=8, solid=True, rotation=rotation)
        self.pos_item: Item | None = None
        self.neg_item: Item | None = None

    def copy(self):
        return Bonder(self.io, self.animation, rotation=self.rotation)

    def add_item(self, item, input_direction) -> bool:
        if input_direction[0] + input_direction[1] <= -1:
            if self.neg_item is None and item is not None:
                self.neg_item = item
                return True
        elif input_direction[0] + input_direction[1] >= 1:
            if self.pos_item is None and item is not None:
                self.pos_item = item
                return True
        return False

    def update(self):
        if self.pos_item is not None and self.neg_item is not None:
            super().update()
            if self.io.connected and self.done:
                for output in self.io.outputs:
                    if self.io.outputs[output] is not None:
                        input_dir = (-self.io.outputs[output][0], -self.io.outputs[output][1])
                        assert self.pos_item is not None #why is python dumb
                        if self.io.outputs[output].add_item(self.pos_item.copy(), input_dir):
                            self.reset()
                            self.pos_item = None
                            self.neg_item = None
                    else:
                        raise StructureManagementError("IO outputs is connected but output is None, likely not updated connection")

class SuperBonder(Bonder):
    def __init__(self, io=StructureIO({(0, -1): None, (0, 1): None, (-1, 0): None}, {(1, 0): None}), animation=None, rotation=0):
        super().__init__(io, animation, rotation)
        self.name = "super_bonder"
        self.build_speed = 4
        self.build_difficulty = 8

    def copy(self):
        return SuperBonder(self.io, self.animation, rotation=self.rotation)
        