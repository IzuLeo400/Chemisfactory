from scripts.tiles.item import Item
from scripts.tiles.molecule import Atom, Molecule
from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.exceptions.CustomErrors import StructureManagementError
from Assets import assets

class Bonder(Structure):
    def __init__(self, pose, io=StructureIO({(0, -1): None, (0, 1): None}, {(1, 0): None}), animation=None, rotation=0, ui=None):
        super().__init__("bonder", pos=pose, io=io, animation=animation, build_speed=10, build_difficulty=8, solid=False, rotation=rotation, ui=ui, 
                         description="Bonds two atoms or molecules together to create a new molecule. Put a hydrogen in one end and a Oxygen in the other and something fancy might pop out. See how many different molecules you can make. However if you try to put together two molecules that can't be bonded then the bonder will cease to function and outline in red.")
        self.pos_item: Atom | Molecule | None = None
        self.neg_item: Atom | Molecule | None = None
        self.io.m_structure = self
        self.stopped = False

    def copy(self):
        return Bonder(self.pos, self.io.copy(), self.animation, rotation=self.rotation, ui=self.ui)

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

    def has_item(self, input_direction):
        if input_direction[0] + input_direction[1] <= -1:
            if self.neg_item is not None:
                return True
        elif input_direction[0] + input_direction[1] >= 1:
            if self.pos_item is not None:
                return True
        return False

    def update(self):
        #print("update bonder")
        if not self.stopped and self.pos_item != None and self.neg_item != None:
            #print("has items: ", self.pos_item, self.neg_item)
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
                            self.animation = assets["Tiles"]["Structures"]["Bonder"]
                            #print(f"Successfully combined {self.pos_item.name} and {self.neg_item.name} into {molecule.name}")
                            if self.io.outputs[output].add_item(molecule, input_dir):
                                self.reset()
                                self.pos_item = None
                                self.neg_item = None
                                return True
                        else:
                            self.animation = assets["Tiles"]["Structures"]["BrokenBonder"]
                            self.stopped = True
                    else:
                        raise StructureManagementError("IO outputs is connected but output is None, likely not updated connection")
        return False