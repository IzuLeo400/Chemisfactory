from random import random

from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.ui_elements.interactable import Interactable
from Assets import assets
from constants import Constants
from scripts.tiles.molecule import Atom, Molecule

class Task():
    def __init__(self, items: list[Molecule | Atom], rewards: list[Structure]):
        self.items = items
        self.rewards = rewards

class Goal(Structure):
    def __init__(self, pose, animation, ui, rotation=0):
        super().__init__("goal", pose, StructureIO({(-1, 0): None, (1, 0): None, (0, -1): None,(0, 1): None}, {}, self), 16, animation, solid=True, rotation=rotation, build_speed=0)
        self.inventory = Interactable("goal", ui, assets["UI"]["Inventory"], ui.text, 24, pose=(450, 352), size=(1, 1), border=Constants.inventory_border*2, top_border=Constants.inventory_border*2, draggable=True, exit=False, is_open=False, border_color=((60, 157, 95)))
                
    def add_item(self, item, output_dir) -> bool:
        return True

    