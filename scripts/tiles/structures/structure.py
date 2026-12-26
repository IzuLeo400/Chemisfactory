import math
import traceback

import pygame

from scripts.exceptions.CustomErrors import StructureManagementError, UninitiatedValueError
from scripts.tiles.item import Item
from scripts.tiles.sources import Source
from scripts.tiles.tile import Tile


class StructureIO():
    def __init__(self, inputs: dict, outputs: dict, structure=None):
        self.inputs = inputs
        self.outputs = outputs
        self.io = {"inputs": inputs, "outputs": outputs}
        #example io: {(x_offset, y_offset): tile, (x_offset2, y_offset2): tile2}
        self.connected = False #True when all inputs and outputs exist and are connected
        self.m_structure: Structure | None = structure #Set in the creation of the Structure Class

    def get_output_tiles(self):
        tiles = []
        for output in self.outputs:
            tiles.append(self.outputs[output])
        return tiles

    def get_input_tiles(self):
        tiles = []
        for input in self.inputs:
            tiles.append(self.inputs[input])
        return tiles

    def flip(self) -> bool:
        inputs = {}
        for input in self.io["inputs"]:
            inputs[(input[0], -input[1])] = None
        outputs = {}
        for output in self.io["outputs"]:
            outputs[(output[0], -output[1])] = None
        if self.io["inputs"] == inputs and self.io["outputs"] == outputs:
            return False
        self.io = {"inputs": inputs, "outputs": outputs}
        return True

    def update_rotation(self, rotation):
        #x' = vx * cos(r) - vy * sin(r) + x
        #y' = vx * sin(r) + vy * cos(r) + y
        new_inputs = {}
        new_outputs = {}
        for input in self.io["inputs"]:
            new_input = (self.fix_trig(input[0] * math.cos(math.radians(rotation)) - input[1] * math.sin(math.radians(rotation))), 
                         self.fix_trig(input[0] * math.sin(math.radians(rotation)) + input[1] * math.cos(math.radians(rotation))))
            new_inputs[new_input] = None
        for output in self.io["outputs"]:
            new_output = (self.fix_trig(output[0] * math.cos(math.radians(rotation)) - output[1] * math.sin(math.radians(rotation))), 
                          self.fix_trig(output[0] * math.sin(math.radians(rotation)) + output[1] * math.cos(math.radians(rotation))))
            new_outputs[new_output] = None
        self.inputs = new_inputs
        self.outputs = new_outputs
        self.connections = (0, 0) # (number of connected inputs, number of connected outputs)
        #print(f"Structure {self.m_structure.name} outputs is now None: {self.outputs}")

    def fix_trig(self, value):
        if (abs(value) < 0.1):
            return 0
        return value

    def update_positions(self, pos, tilemap, update_neighbors=True):
        for input in self.inputs:
            input_pos = (input[0] + pos[0], input[1] + pos[1])
            #print("input", input) print("pos", pos) print("input pos: ", input_pos)
            if input_pos in tilemap:
                if issubclass(tilemap[input_pos].__class__, Source):
                    self.inputs[input] = tilemap[input_pos].miner
                else:
                    self.inputs[input] = tilemap[input_pos]
                if update_neighbors:
                    if issubclass(self.inputs[input].__class__, Structure):
                        self.inputs[input].update_io(tilemap, False)
                        #print(f"updating tile @ {input_pos}, its new output is {self.inputs[input].update_io(tilemap, False).outputs}")
                    else:
                        #print(f"input tile @ {input_pos} is not a structure, cannot update its io")
                        pass

        for output in self.outputs:
            output_pos = (output[0] + pos[0], output[1] + pos[1])
           #print("output pos: ", output_pos)
            if output_pos in tilemap:
                self.outputs[output] = tilemap[output_pos]
               #print(f"output tile @ {output_pos} is {self.outputs[output].name} and this structure {self.m_structure.name}'s new output is {self.outputs[output]}")
                if update_neighbors:
                    if issubclass(tilemap[output_pos].__class__, Structure):
                        self.outputs[output].update_io(tilemap, False)
                        #print(f"updating tile @ {output_pos}, its new input is {self.outputs[output].update_io(tilemap, False).inputs}")
            else:
               #print(f"Output position {output_pos} not in tilemap, cannot update output for structure {self.m_structure.name}")
               pass

        self.update_connection()

    def update_connection(self):
        if self.m_structure is None:
            raise StructureManagementError("StructureIO has no associated structure, make sure you set the structure when creating the StructureIO object or directly after")

        inputs = 0
        for input in self.inputs:
            if self.update_input(input):
                inputs += 1
            
        outputs = 0
        for output in self.outputs:
            if self.update_output(output):
                outputs += 1

        self.connections = (inputs, outputs)
        if (inputs > 0 or len(self.inputs) == 0) and (outputs > 0 or len(self.outputs) == 0):
            self.connected = True
            return True
        self.connected = False
        return False

    def update_input(self, input):
        if self.inputs[input] == None:
            return False
        if issubclass(self.inputs[input].__class__, Source):
            structure = self.inputs[input].miner
        else:
            structure = self.inputs[input]
            #if update_neighbors:
            #print(f"connection input tile @ {structure.pos} is {structure.name}")
        if structure == None:
            return False
        if (-input[0], -input[1]) not in structure.io.outputs or structure.io.outputs[(-input[0], -input[1])] != self.m_structure:
            #print("failed here, not identical structures: ", structure.io.outputs, self.m_structure)
            return False
        return True

    def update_output(self, output):
        if self.outputs[output] == None or issubclass(self.outputs[output].__class__, Source):
            return False
        else:
            structure = self.outputs[output]
            #if update_neighbors:
                #print(f"connection output tile @ {structure.pos} is {structure.name}")
        if (-output[0], -output[1]) in structure.io.inputs:
            output_tile_input = structure.io.inputs[(-output[0], -output[1])]
            if (not (issubclass(output_tile_input.__class__, Source) and output_tile_input.miner == self.m_structure) and output_tile_input != self.m_structure):
                return False
        else:
            return False
        return True

    def copy(self):
        return StructureIO(self.io["inputs"], self.io["outputs"], self.m_structure)
    
class Structure(Item):
    def __init__(self, name, pos=(None, None), io=StructureIO({}, {}, None), size=16, animation=None, build_speed=1, build_difficulty=4, action_speed=1, action_difficulty=5, rotation=0, source=None, solid=True, ui=None, flipped=False, description=""):
        super().__init__(name, pos, size, animation, solid=solid, rotation=rotation)
        self.build_speed = build_speed
        self.build_difficulty = build_difficulty
        self.action_speed = action_speed
        self.action_difficulty = action_difficulty
        self.source = source
        self.io: StructureIO = io
        self.done = False
        self.progress = 0
        self.ui = ui
        self.flipped = flipped
        self.description = description

    def render(self, surface, offset=(0, 0), img=None, tilemap=True, debug=False):
        if self.source is not None:
            self.source.render(surface, offset)
            if (debug and self.pos != None):
                pygame.draw.rect(surface, (0, 200, 0) if self.io.connected else (200, 0, 0), 
                pygame.Rect((self.pos[0] * self.size - offset[0], self.pos[1] * self.size - offset[1]), (4, 4)))
        if self.pos != None:
            if tilemap:
                pos = (self.pos[0] * self.size - offset[0],
                        self.pos[1] * self.size - offset[1])
                surface.blit(pygame.transform.rotate(self.animation.img(self.flipped), -self.rotation), pos)   
                if (debug):
                    pygame.draw.rect(surface, (0, 200, 0) if self.io.connected else (200, 0, 0), pygame.Rect(pos, (4, 4)))
                return
        else:
            raise UninitiatedValueError("Tile position is None, cannot render tile without a position.")
        
        super().render(surface, offset)

    def flip(self):
        if self.io.flip():
            self.flipped = not self.flipped
            self.io.update_rotation(self.rotation)

    def update_io(self, tilemap, update_neighbors=True):
        self.io.update_rotation(self.rotation)
        self.io.update_positions(self.pos, tilemap, update_neighbors) 
        return self.io

    def copy(self):
        return Structure(self.name, self.pos, self.io.copy(), self.size, self.animation, self.build_speed, self.build_difficulty, self.action_speed, self.action_difficulty, self.rotation, self.source, self.solid)

    def update(self) -> bool:
        #Can add an animation based on self.progress for all structures
        if not self.done:
            self.progress += self.action_speed / 60
            if self.progress >= self.action_difficulty:
                self.done = True
                return True
        return False

    def reset(self):
        self.done = False
        self.progress = 0

    def delete(self):
        pass