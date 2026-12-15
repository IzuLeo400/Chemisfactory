from scripts.tiles.item import Item
from scripts.tiles.molecule import Atom, Molecule
from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.exceptions.CustomErrors import StructureManagementError

class Bonder(Structure):
    def __init__(self, io=StructureIO({(0, -1): None, (0, 1): None}, {(1, 0): None}), animation=None, rotation=0, ui=None):
        super().__init__("bonder", io=io, animation=animation, build_speed=10, build_difficulty=8, solid=True, rotation=rotation, ui=ui)
        self.pos_item: Atom | Molecule | None = None
        self.neg_item: Atom | Molecule | None = None
        self.io.m_structure = self

    def copy(self):
        return Bonder(self.io.copy(), self.animation, rotation=self.rotation, ui=self.ui)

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
        #print("update bonder")
        if self.pos_item is not None and self.neg_item is not None:
            #print("has items: ", self.pos_item.name, self.neg_item.name)
            super().update()
            #print("done: ", self.done, "connected: ", self.io.connected)
            if self.io.connected and self.done:
                for output in self.io.outputs:
                    if self.io.outputs[output] is not None:
                        input_dir = (-output[0], -output[1])
                        assert self.pos_item is not None and self.neg_item is not None
                        #print(self.ui)
                        molecule = Molecule.combine(self.pos_item, self.neg_item, self.ui)
                        if molecule is not None:
                            #print(f"Successfully combined {self.pos_item.name} and {self.neg_item.name} into {molecule.name}")
                            if self.io.outputs[output].add_item(molecule, input_dir):
                                self.reset()
                                self.pos_item = None
                                self.neg_item = None
                        else:
                            #Need to implement a way to deal with impossible combinations and let the player know
                            raise StructureManagementError(f"Cannot combine {self.pos_item.name} and {self.neg_item.name} into a molecule, this error is my fault I need to remedy this case")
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
        