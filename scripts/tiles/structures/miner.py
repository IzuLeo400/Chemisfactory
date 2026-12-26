import pygame

from scripts.tiles.structures.structure import Structure, StructureIO

class Miner(Structure):
    def __init__(self, pos, size, img, build_speed=4, build_difficulty=7, rotation=0, source=None, solid=True):
        super().__init__("miner", pos, StructureIO({}, {(1, 0): None}, self), size, img, build_speed=build_speed, build_difficulty=build_difficulty, rotation=rotation, source=source, solid=solid,
                         description="Extracts atoms from the various sources scattered around the map. Build it on top of any source, hook up a belt and you are good to go.")

    def copy(self):
        return Miner(self.pos, self.size, self.animation, build_speed=self.build_speed, build_difficulty=self.build_difficulty, rotation=self.rotation, source=self.source, solid=self.solid)

    def update_output(self) -> bool:
        if self.source != None:
            return self.source.update_output()
        return False