import io

import pygame
import math

from scripts.exceptions.CustomErrors import StructureManagementError
from scripts.tiles.item import Item
from scripts.tiles.molecule import Atom, Molecule
from scripts.tiles.structures.structure import Structure, StructureIO

class BeltBase(Structure):
    def add_item(self, item, output_dir) -> bool:
        if self.item == None and item != None:
            self.item = item
            assert self.item is not None
            self.item.pos = self.pos
            return True
        else:
            return False

    def update(self):
        if self.item != None:
            super().update()
            if self.io.connected and self.done:
                for output in self.io.outputs:
                    assert self.item is not None
                    if self.io.outputs[output] != None:
                        if self.io.outputs[output].add_item(self.item.copy(), (-output[0], -output[1])):
                            self.reset()
                            self.item = None
                    else:
                        raise StructureManagementError("IO outputs is connected but output is None, likely not updated connection")

class Belt(BeltBase):
    def __init__(self, pos, size, animation, rotation=0):
        super().__init__("belt", pos, StructureIO({(-1, 0): None}, {(1, 0): None}, self), size, animation, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation)
        self.item: Atom | Molecule | Item | None = None
        self.name = "belt"

    def copy(self):
        return Belt(self.pos, self.size, self.animation, rotation=self.rotation)

    def render_item(self, surface, offset=(0, 0), debug=False):
        if self.item != None and self.pos != None:
            pos = (-offset[0] + self.pos[0] * self.size - math.cos(math.radians(self.rotation)) * self.size / 2 + math.cos(math.radians(self.rotation)) * self.progress,
                    -offset[1] + self.pos[1] * self.size - math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress)
            self.item.belt_render(surface, pos)
            #print(self.item.name, " rendered on belt at: ", pos)

class BeltRight(BeltBase):
    def __init__(self, pos, size, animation, rotation=0):
            super().__init__("belt_right", pos, StructureIO({(-1, 0): None}, {(0, 1): None}, self), size, animation, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation)
            self.item: Atom | Molecule | Item | None = None

    def copy(self):
        return BeltRight(self.pos, self.size, self.animation, rotation=self.rotation)
    
    def render_item(self, surface, offset=(0, 0), debug=False):
        if self.item != None and self.pos != None:
            pos = [-offset[0] + self.pos[0] * self.size,
                    -offset[1] + self.pos[1] * self.size]
            #print("progress: ", self.progress, " self.rotation: ", self.rotation, " pos: ", pos)
            if self.progress <= self.action_difficulty/2:
                pos[0] += math.cos(math.radians(self.rotation)) * self.progress - math.cos(math.radians(self.rotation)) * self.size / 2
                pos[1] += math.sin(math.radians(self.rotation)) * self.progress - math.sin(math.radians(self.rotation)) * self.size / 2
            else:
                pos[0] += + math.sin(math.radians(self.rotation)) * self.size/2 - math.sin(math.radians(self.rotation)) * self.progress
                pos[1] += -math.cos(math.radians(self.rotation)) * self.size/2 + math.cos(math.radians(self.rotation)) * self.progress
            self.item.belt_render(surface, pos)
            #print(self.item.name, " rendered on belt at: ", pos)

class BeltLeft(BeltBase):
    def __init__(self, pos, size, animation, rotation=0):
            super().__init__("belt_left", pos, StructureIO({(-1, 0): None}, {(0, -1): None}, self), size, animation, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation)
            self.item: Atom | Molecule | Item | None = None

    
    def copy(self):
        return BeltLeft(self.pos, self.size, self.animation, rotation=self.rotation)
    
    def render_item(self, surface, offset=(0, 0), debug=False):
        if self.item != None and self.pos != None:
            pos = [-offset[0] + self.pos[0] * self.size,
                    -offset[1] + self.pos[1] * self.size]
            if self.progress <= self.action_difficulty/2:
                pos[0] += math.cos(math.radians(self.rotation)) * self.progress - math.cos(math.radians(self.rotation)) * self.size / 2
                pos[1] += math.sin(math.radians(self.rotation)) * self.progress - math.sin(math.radians(self.rotation)) * self.size / 2
            else:
                pos[0] += - math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress
                pos[1] += math.cos(math.radians(self.rotation)) * self.size / 2 - math.cos(math.radians(self.rotation)) * self.progress
            self.item.belt_render(surface, pos)
            #print(self.item.name, " rendered on belt at: ", pos)