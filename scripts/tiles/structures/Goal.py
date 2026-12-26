from __future__ import annotations
from random import random

from scripts.tiles.structures.structure import Structure, StructureIO
from scripts.ui_elements.inventory.interactable import Interactable
from Assets import assets
from constants import Constants
from scripts.tiles.molecule import *
from scripts.tiles.structures.belt import *
from scripts.tiles.structures.miner import Miner
from scripts.tiles.structures.bonder import Bonder
from scripts.tiles.structures.storage import Storage

class TaskManager(): #Control-Alt-Delete am I right
    def __init__(self, ui):
        self.task_idx = -1

        belt = Belt((0, 0), 16, assets["Tiles"]["Structures"]["Belt"], ui)
        belt_turn = BeltTurn((0, 0), 16, assets["Tiles"]["Structures"]["BeltTurn"], ui)
        belt_splitter = BeltSplitter((0, 0), assets["Tiles"]["Structures"]["BeltSplitter"], ui)
        belt_merger = BeltMerger((0, 0), assets["Tiles"]["Structures"]["BeltMerger"], ui)
        miner = Miner((0, 0), 16, assets["Tiles"]["Structures"]["Miner"])
        bonder = Bonder((0, 0), animation=assets["Tiles"]["Structures"]["Bonder"], ui=ui)
        storage = Storage((0, 0), animation=assets["Tiles"]["Structures"]["Storage"], ui=ui)

        self.tasks = [
            Task([(Hydrogen(), 2, 0)], []), 
            Task([(Hydrogen(), 5, 0), (Oxygen(), 3, 0), (Iron(), 2, 0)], [(belt, 30), (belt_turn, 10), (miner, 5)]), 
            Task([(Hydrogen(), 30, 0), (Oxygen(), 20, 0), (Iron(), 10, 0)], [(belt, 40), (belt_turn, 25), (miner, 3), (bonder, 5)]), 
            Task([(Hydroxyl(), 10, 0), (Hydridoiron(), 10, 0), (Wustite(), 10, 0)], [(belt, 80), (miner, 10), (bonder, 10), (storage, 5)]),
            Task([(Dihydrogen(), 20, 0), (Dioxygen(), 20, 0)], [(storage, 10), (miner, 10)]),  
            Task([(Water(), 25, 0), (HydrogenPeroxide(), 25, 0)], [(bonder, 20), (belt_turn, 40), (belt_splitter, 10), (belt_merger, 10)]), 
            Task([(FerrylIon(), 50, 0)], [(storage, 10), (belt_splitter, 15), (belt_merger, 15)]), 
            Task([(Hematite(), 30, 0), (Magnetite(), 40, 0)], [(belt, 100), (belt_turn, 50)]), 
            Task([(IronOxyhydroxide(), 25, 0), (Monohydroxoiron(), 30, 0)], [(belt, 200), (belt_turn, 80), (bonder, 20)]), 
            Task([(IronHydroxide(), 50, 0)], [])
            
        ]

    def next(self) -> Task | None:
        self.task_idx += 1
        if self.task_idx == len(self.tasks):
            return None
        return self.tasks[self.task_idx]
        
class Task():
    def __init__(self, items: list[tuple[Molecule | Atom, int, int]], rewards: list[tuple[Structure, int]]):
        #(item, amount required, amount received)
        self.items = items
        self.rewards = rewards
        self.complete = False

    def add_item(self, item, quantity=1) -> int:
        for items_idx in range(len(self.items)):
            if self.items[items_idx][0].name == item.name:
                if self.items[items_idx][1] > self.items[items_idx][2]:
                    if self.items[items_idx][2] + quantity > self.items[items_idx][1]:
                        received = self.items[items_idx][1]
                        used = self.items[items_idx][1] - self.items[items_idx][2]
                    else:
                        received = self.items[items_idx][2] + quantity
                        used = quantity
                    self.items[items_idx] = (self.items[items_idx][0], self.items[items_idx][1], received)
                    self.complete = self.is_completed()
                    return used
                return 0
        return 0

    def is_completed(self):
        for items in self.items:
            if items[1] > items[2]:
                return False
        return True
                
class Goal(Structure):
    def __init__(self, pose, animation, ui, rotation=0):
        super().__init__("goal", pose, StructureIO({(-1, 0): None, (1, 0): None, (0, -1): None,(0, 1): None}, {}, self), 16, animation, solid=True, rotation=rotation, build_speed=0, 
                         description="To get more cool buildings you have to deliver the requested items into this structures maw. It is hungry. Hook it up to belts to deliver molecules and atoms autonomously or left click on it to open manual input")
        self.inventory = Interactable("goal", ui, assets["UI"]["Inventory"], ui.text, 24, pose=(450, 352), size=(1, 1), border=Constants.inventory_border*2, top_border=Constants.inventory_border*2, draggable=True, exit=False, is_open=False, border_color=((60, 157, 95)))
        self.task_manager = TaskManager(ui)
        self.task = self.task_manager.next()
        ui.goal_info.goal = self
        ui.tutorial.tutorial.task_manager = self.task_manager
        self.ui = ui

    def has_item(self, output_dir):
        return False
                
    def add_item(self, item, output_dir) -> bool:
        if item.name not in Molecule.created_molecules:
            self.ui.create_new_info(item)
        if self.task != None:
            self.task.add_item(item)
        return True

    def update(self) -> bool:
        if not self.inventory.items[(0, 0)].is_empty():
            item = self.inventory.items[(0, 0)].get_item()
            if issubclass(item.__class__, Molecule) or issubclass(item.__class__, Atom):
                if item.name not in Molecule.created_molecules:
                    self.ui.create_new_info(item)
            if self.task != None:
                self.inventory.items[(0, 0)].subtract(self.task.add_item(self.inventory.items[(0, 0)].get_item(), self.inventory.items[(0, 0)].get_quantity()))
        
        if self.task != None:
            if self.task.complete:
                for reward in self.task.rewards:
                    self.ui.add_item(reward[0], reward[1])
                self.task = self.task_manager.next()

        return True
    