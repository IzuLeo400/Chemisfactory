import math

import pygame
from scripts.constants import Constants
from scripts.exceptions.CustomErrors import StructureManagementError, UninitiatedValueError
from scripts.sprites import Animation
from scripts.tiles.item import Item
from scripts.tiles.tile import Tile
from scripts.tiles.molecule import Hydrogen, Oxygen, Iron

class Source(Tile):
    """
    Initialize a source tile.

    :param pos: -- Tuple (x, y) -- The position of the source tile on the tilemap
    :param size: -- int -- The size of the source tile.
    :param img: -- pygame.Surface -- The image for the source tile.
    :param solid: -- bool -- Whether the tile has collisions
    :param mining_speed: -- float -- The speed at which the progress bar fills up, this is in tiles per second
    :param difficulty: -- int -- The size of the progress bar in tiles, this is used to determine how long it takes to mine the source, the higher the difficulty, the longer it takes to mine
    """
    def __init__(self, pos, size, img, solid, mining_speed, difficulty, item):
        super().__init__(pos, size, img, solid)
        self.mining = False
        self.mining_speed = mining_speed
        self.difficulty = difficulty
        self.item = item
        self.miner = None

    def add_miner(self, structure):
        if self.miner == None and structure != None:
            self.miner = structure
            assert self.miner is not None
            self.miner.pos = self.pos
            self.miner.source = self
            self.miner.action_speed = self.mining_speed
            self.miner.action_difficulty = self.difficulty
            self.mining = True
            self.miner.update
            return True
        return False

    def remove_miner(self):
        if self.miner != None:
            miner = self.miner
            self.mining = False
            self.miner = None
            return miner
        raise StructureManagementError("Attempted to remove a miner from a source without a miner")

    def render(self, surface, offset=(0, 0), img=None, tilemap=False, debug=False):
        super().render(surface, offset)
        if self.mining and self.miner != None:
            super().render(surface, offset, pygame.transform.rotate(self.miner.animation.img(), -self.miner.rotation))
            #print(f"Rendering miner {self.miner.name} at {self.pos} with rotation {-self.miner.rotation}")
            if (debug and self.pos != None):
                pos = (self.pos[0] * self.size - offset[0],
                        self.pos[1] * self.size - offset[1])
                pygame.draw.rect(surface, (0, 200, 0) if self.miner.io.connected else (200, 0, 0), pygame.Rect(pos, (4, 4)))

    def update(self) -> bool:
        if self.miner != None:
            if not self.update_output():
                return self.miner.update()
        return False

    def update_output(self) -> bool:
        assert self.miner != None
        io = self.miner.io
        if io.connected:
            for output in io.outputs:
                if self.miner.done:
                    #print("io outputs: ", io.outputs, "output: ", output, "io.outputs[output]: ", io.outputs[output])
                    if io.outputs[output] != None:
                        if io.outputs[output].add_item(self.item.copy(), (-output[0], -output[1])):
                            self.miner.reset()
                            return True
                    else:
                        raise StructureManagementError("IO outputs is connected but output is None, likely not updated connection")
        return False

class HydrogenSource(Source):
    def __init__(self, pos, img, size, game):
        super().__init__(pos, size, img, solid=False, mining_speed=2, difficulty=3, item=Hydrogen())

class OxygenSource(Source):
    def __init__(self, pos, img, size, game):
        super().__init__(pos, size, img, solid=False, mining_speed=3, difficulty=5, item=Oxygen())

class IronSource(Source):
    def __init__(self, pos, img, size, game):
        super().__init__(pos, size, img, solid=True, mining_speed=1, difficulty=7, item=Iron())