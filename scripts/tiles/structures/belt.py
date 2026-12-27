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

    def has_item(self, output_dir):
        return self.item != None

    def delete(self):
        if self.item != None and self.ui != None:
            self.ui.add_item(self.item)

    def super(self):
        return super()

    def update(self) -> bool:
        if self.item != None:
            super().update()
            self.update_output()
            return True
        return False

    def update_output(self) -> bool:
        if self.io.connected and self.done and self.item != None:
            for output in self.io.outputs:
                if self.io.outputs[output] != None:
                    if self.io.outputs[output].add_item(self.item.copy(), (-output[0], -output[1])):
                        self.reset()
                        self.item = None
                        return True
                else:
                    raise StructureManagementError("IO outputs is connected but output is None, likely not updated connection")
        return False

class Belt(BeltBase):
    def __init__(self, pos, size, animation, ui, rotation=0):
        super().__init__("belt", pos, StructureIO({(-1, 0): None}, {(1, 0): None}, self), size, animation, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation, ui=ui,
                         description="The gold standard for moving items from one place to the other autonomously.")
        self.item: Atom | Molecule | Item | None = None
        self.name = "belt"

    def copy(self):
        return Belt(self.pos, self.size, self.animation, self.ui, rotation=self.rotation)

    def render_item(self, surface, offset=(0, 0), debug=False):
        if self.item != None and self.pos != None:
            pos = (-offset[0] + self.pos[0] * self.size - math.cos(math.radians(self.rotation)) * self.size / 2 + math.cos(math.radians(self.rotation)) * self.progress,
                    -offset[1] + self.pos[1] * self.size - math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress)
            self.item.belt_render(surface, pos)

class BeltTurn(BeltBase):
    def __init__(self, pos, size, animation, ui, io=None, rotation=0, flipped=False):
            if io == None:
                if flipped:
                    io = StructureIO({(-1, 0): None}, {(0, 1): None}, self)
                else:
                    io = StructureIO({(-1, 0): None}, {(0, -1): None}, self)
            super().__init__("belt turn", pos, io, size, animation, ui=ui, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation, flipped=flipped, 
                             description="Tired of all your belts being nothing but straight? Introducing the turn. This one gives your items a whole new dimension of freedom.")
            self.item: Atom | Molecule | Item | None = None

    def copy(self):
        return BeltTurn(self.pos, self.size, self.animation, self.ui, rotation=self.rotation, flipped=self.flipped)
    
    def render_item(self, surface, offset=(0, 0), debug=False):
        if self.item != None and self.pos != None:
            pos = [-offset[0] + self.pos[0] * self.size,
                    -offset[1] + self.pos[1] * self.size]
            if self.progress <= self.action_difficulty/2:
                pos[0] += math.cos(math.radians(self.rotation)) * self.progress - math.cos(math.radians(self.rotation)) * self.size / 2
                pos[1] += math.sin(math.radians(self.rotation)) * self.progress - math.sin(math.radians(self.rotation)) * self.size / 2
            else:
                if self.flipped:
                    pos[0] += math.sin(math.radians(self.rotation)) * self.size/2 - math.sin(math.radians(self.rotation)) * self.progress
                    pos[1] += -math.cos(math.radians(self.rotation)) * self.size/2 + math.cos(math.radians(self.rotation)) * self.progress
                else:
                    pos[0] += -math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress
                    pos[1] += math.cos(math.radians(self.rotation)) * self.size / 2 - math.cos(math.radians(self.rotation)) * self.progress
            self.item.belt_render(surface, pos)
            #print(self.item.name, " rendered on belt at: ", pos)

class BeltSplitter(BeltBase):
    def __init__(self, pose, animation, ui, rotation=0, io=None, flipped=False):
        if io == None:
            if flipped:
                m_io = StructureIO({(-1, 0): None}, {(1, 0): None, (0, 1): None}, self)
            else:
                m_io = StructureIO({(-1, 0): None}, {(1, 0): None, (0, -1): None}, self)
        else:
            m_io = io
        super().__init__("belt splitter", pose, io=m_io, animation=animation, ui=ui, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation, flipped=flipped,
                         description="A belt with two outputs. It alternates sending items to each side but be careful not to let any of the outputs back up.")
        self.output_option_straight = True
        self.has_output = False
        self.item: Atom | Molecule | Item | None = None

    def copy(self):
        return BeltSplitter(self.pos, self.animation, self.ui, self.rotation, flipped=self.flipped)

    def check_outputs(self):
        outputs = {}
        if self.io.connected:
            for output in self.io.outputs:
                if self.io.outputs[output] != None:
                    if not self.io.outputs[output].has_item((-output[0], -output[1])):
                        outputs[output] = True
        if len(outputs) == 0:
            self.has_output = False
            return False
        if len(outputs) == 1:
            if next(iter(outputs)) == next(iter(self.io.outputs)):
                self.output_option_straight = True
            else:
                self.output_option_straight = False
            self.has_output = True
            return True
        if len(outputs) == 2:
            self.has_output = True
            return True
        return False

    def update_progress(self):
        if not self.done:
            if self.progress >= self.action_difficulty/2 and not self.has_output:
                if self.check_outputs():
                    self.progress += self.action_speed / 60
                return False
            self.progress += self.action_speed / 60
            if self.progress >= self.action_difficulty:
                self.done = True
                return True
        return False

    def update(self):
        if self.item != None:
            assert self.item is not None
            self.update_progress()
            if self.io.connected and self.done:
                for output in self.io.outputs:
                    if self.io.outputs[output] != None:
                        if self.io.connections[1] == 2:
                            if output == next(iter(self.io.outputs)) and self.output_option_straight or output != next(iter(self.io.outputs)) and not self.output_option_straight:
                                if self.io.outputs[output].add_item(self.item.copy(), (-output[0], -output[1])):
                                    self.has_output = False
                                    self.reset()
                                    self.item = None
                                    self.output_option_straight = not self.output_option_straight
                                    return True
                        else:
                            if output == next(iter(self.io.outputs)):
                                self.output_option_straight = True
                            else:
                                self.output_option_straight = False
                            if self.io.outputs[output].add_item(self.item.copy(), (-output[0], -output[1])):
                                self.has_output = False
                                self.reset()
                                self.item = None
                                return True
        return False


    def render_item(self, surface, offset=(0,0), debug=False):
        if self.item != None and self.pos != None:
            if self.output_option_straight:
                pos = (-offset[0] + self.pos[0] * self.size - math.cos(math.radians(self.rotation)) * self.size / 2 + math.cos(math.radians(self.rotation)) * self.progress,
                        -offset[1] + self.pos[1] * self.size - math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress)
            else:
                pos = [-offset[0] + self.pos[0] * self.size,
                        -offset[1] + self.pos[1] * self.size]
                if self.progress <= self.action_difficulty/2:
                    pos[0] += math.cos(math.radians(self.rotation)) * self.progress - math.cos(math.radians(self.rotation)) * self.size / 2
                    pos[1] += math.sin(math.radians(self.rotation)) * self.progress - math.sin(math.radians(self.rotation)) * self.size / 2
                else:
                    if self.flipped:
                        pos[0] += math.sin(math.radians(self.rotation)) * self.size/2 - math.sin(math.radians(self.rotation)) * self.progress
                        pos[1] += -math.cos(math.radians(self.rotation)) * self.size/2 + math.cos(math.radians(self.rotation)) * self.progress
                    else:
                        pos[0] += -math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress
                        pos[1] += math.cos(math.radians(self.rotation)) * self.size / 2 - math.cos(math.radians(self.rotation)) * self.progress
            self.item.belt_render(surface, pos)

class BeltMerger(BeltBase):
    def __init__(self, pose, animation, ui, rotation=0, io=StructureIO({(0, -1): None, (0, 1): None}, {(1, 0): None})):
        io.m_structure = self
        super().__init__("belt merger", pose, io=io, animation=animation, ui=ui, build_speed=30, build_difficulty=3, action_speed=16, action_difficulty=16, solid=False, rotation=rotation,
                         description="Bring two belts together, alternating each input. A necessary structure for the fabled sushi belt.")
        self.input_option_left = True
        self.item: Atom | Molecule | Item | None = None

    def copy(self):
        return BeltMerger(self.pos, self.animation, self.ui, self.rotation, self.io.copy())

    def update(self) -> bool:
        if self.update_output():
            return self.update_input()
        return False

    def update_output(self) -> bool:
        if self.item != None:
            assert self.item is not None
            super().super().update()
            if self.io.connected and self.done:
                for output in self.io.outputs:
                    if self.io.outputs[output] != None:
                        if self.io.outputs[output].add_item(self.item.copy(), (-output[0], -output[1])):
                            self.reset()
                            self.item = None
                            self.input_option_left = not self.input_option_left
                            return True
                    else:
                        raise StructureManagementError("IO outputs is connected but output is None, likely not updated connection")
        else:
            return True
        return False

    def update_input(self) -> bool:
        if self.item == None and self.io.connected:
            for input in self.io.inputs:
                if self.io.inputs[input] != None:
                    if input == next(iter(self.io.inputs)) and self.input_option_left or input != next(iter(self.io.inputs)) and not self.input_option_left:
                        return self.io.inputs[input].update_output()      
        return False

    def render_item(self, surface, offset=(0,0), debug=False):
            if self.item != None and self.pos != None:
                if self.progress >= self.action_difficulty/2:
                    pos = (-offset[0] + self.pos[0] * self.size - math.cos(math.radians(self.rotation)) * self.size / 2 + math.cos(math.radians(self.rotation)) * self.progress,
                            -offset[1] + self.pos[1] * self.size - math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress)
                else:
                    pos = [-offset[0] + self.pos[0] * self.size,
                            -offset[1] + self.pos[1] * self.size]
                    if not self.input_option_left:
                        pos[0] += -math.sin(math.radians(self.rotation)) * self.size / 2 + math.sin(math.radians(self.rotation)) * self.progress
                        pos[1] += math.cos(math.radians(self.rotation)) * self.size / 2 - math.cos(math.radians(self.rotation)) * self.progress
                    else:
                        pos[0] += math.sin(math.radians(self.rotation)) * self.size/2 - math.sin(math.radians(self.rotation)) * self.progress
                        pos[1] += -math.cos(math.radians(self.rotation)) * self.size/2 + math.cos(math.radians(self.rotation)) * self.progress
                self.item.belt_render(surface, pos)

    def add_item(self, item, output_dir) -> bool:
            if self.item == None and item != None:
                self.item = item
                assert self.item is not None
                self.item.pos = self.pos
                for output in self.io.outputs:
                    if math.sin(math.atan2(output_dir[0], output_dir[1]) - math.atan2(output[0], output[1])) == 1:
                        self.input_option_left = True
                    else:
                        self.input_option_left = False
                return True
            else:
                return False