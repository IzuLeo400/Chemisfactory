from random import random

from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.ui_elements.inventory.interactable import Interactable
from Assets import assets
from constants import Constants


class Storage(Structure):
    def __init__(self, pose, animation, ui, rotation=0):
        super().__init__("storage", pose, StructureIO({(-1, 0): None}, {}, self), 16, animation, build_speed=3, build_difficulty=4, solid=False, rotation=rotation, 
                         description="You can store items in here. Right click to open its inventory.")
        pose = (50 + (int)(random() * 50), 50 + (int)(random() * 50))
        self.inventory = Interactable(f"storage_{pose}", ui, assets["UI"]["Inventory"], ui.text, 24, pose=pose, size=(3, 3), border=Constants.inventory_border, top_border=Constants.inventory_top_border, draggable=True, exit=True, is_open=False,)
        self.ui = ui

    def has_item(self, output_dir):
        return False

    def add_item(self, item, output_dir):
        name = item.name
        for inventory_slot in self.inventory.items:
            item_check = self.inventory.items[inventory_slot].get_item()
            if item_check != None and item_check.name == name:
                self.inventory.items[inventory_slot].add_item()
                return True
        for inventory_slot in self.inventory.items:
            if self.inventory.items[inventory_slot].is_empty():
                item.pos = inventory_slot
                self.inventory.items[inventory_slot].set_item(item)
                return True
        return False

    def copy(self):
        return Storage(self.pos, self.animation, self.ui, self.rotation)

    def delete(self):
        for slot_loc in self.inventory.items:
            slot = self.inventory.items[slot_loc]
            if not slot.is_empty():
                self.ui.add_item(slot.get_item(), slot.get_quantity())
        self.inventory.delete()
    