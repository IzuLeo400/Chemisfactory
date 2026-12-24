from random import random

from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.ui_elements.interactable import Interactable
from Assets import assets
from constants import Constants

class Goal(Structure):
    def __init__(self, pose, animation, ui, rotation=0):
        super().__init__("storage", pose, StructureIO({(-1, 0): None, (1, 0): None, (0, -1): None,(0, 1): None}, {}, self), 16, animation, solid=True, rotation=rotation, build_speed=0)
        self.ui = ui

    def add_item(self, item, output_dir) -> bool:
        return True

    