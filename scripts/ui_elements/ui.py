from random import Random, random

from scripts.exceptions.CustomErrors import InventoryItemManagementError
from scripts.tiles.molecule import Hydroxyl, Molecule, Water
from scripts.ui_elements.infos.catalog import Catalog
from scripts.ui_elements.infos.molecule_info import MoleculeInfo
from scripts.ui_elements.inputs import Input
from scripts.ui_elements.inventory.interactable import Interactable
from scripts.ui_elements.inventory.hotbar import Hotbar
from scripts.ui_elements.inventory.inventory import Inventory
from scripts.ui_elements.mouse import Cursor
from constants import Constants 
from scripts.ui_elements.text import Text
from scripts.ui_elements.window import Window
from scripts.tiles.item import Item
from scripts.ui_elements.infos.vocab import Vocab
from scripts.tiles.tile import Tile
from scripts.ui_elements.infos.goal_info import GoalInfo
from scripts.ui_elements.infos.structure_info import StructureInfo
from scripts.ui_elements.infos.tutorial_info import TutorialInfo

class Manager():
    def __init__(self, selected_tile=(None, None), interactable=None):
        self.selected_tile = selected_tile
        self.interactable = interactable
        self.selected_item = None

    def set_selected_tile(self, selected_tile):
        self.selected_tile = selected_tile

    def get_selected_tile(self) -> tuple[int, int]:
        return self.selected_tile
    
    def set_interactable(self, interactable):
        self.interactable = interactable

    def get_interactable(self) -> Interactable | None:
        return self.interactable
    
    def set_selected_item(self, item):
        self.selected_item = item

    def get_selected_item(self) -> Item | None:
        return self.selected_item

class UI:
    def __init__(self, game, assets, input, tile_size):
        self.input: Input = input
        self.game = game
        self.assets = assets
        self.tile_size = tile_size
        self.debug = False
        self.open_interactables = {}
        self.all_windows = {}
        self.render_order = ["molecule_catalog"]

        self.manager = Manager()
        self.text = Text()
        self.vocab = Vocab(self)
        self.molecule_catalog = Catalog(self, self.vocab)

        self.open_interactables["molecule_catalog"] = self.molecule_catalog
        self.all_windows["molecule_catalog"] = self.molecule_catalog
        
        self.goal_info = GoalInfo(self)

        self.hotbar = Hotbar("hotbar", self, assets["Inventory"], self.text, tile_size, 
                             ( Constants.screen_width/4 - self.tile_size*Constants.hotbar_width/2, Constants.screen_height/2 - self.tile_size*2), 
                             (Constants.hotbar_width, 1), self.input.get_hotkeys, is_open=True)
        
        self.inventory = Inventory("inventory", self, assets["Inventory"], self.text, tile_size, 
                                      (Constants.screen_width/4 - tile_size*(Constants.inventory_width-1)/2, Constants.screen_height/4 - self.tile_size*Constants.inventory_height/2),
                                      (Constants.inventory_width, Constants.inventory_height), 
                                      self.input.get_hotkeys, Constants.inventory_border, Constants.inventory_top_border, draggable=True, exit=True)

        self.tutorial = TutorialInfo(self)
        
        self.cursor = Cursor(self, self.input.mouse, assets["Cursor"], Constants.tile_size)
        
    def update(self, offset=(0, 0)):
        self.input.update_mouse()
        self.cursor.update(offset)

        last_keyboard = self.input.get_keyboard().copy()
        self.input.update_keyboard()      
        keyboard = self.input.get_keyboard()
        for idx in range(keyboard.__len__()):
            if keyboard[idx] and not last_keyboard[idx]:
                self.input.keyboard.keypress(idx, self)

        order_copy = self.render_order.copy()
        order_copy.reverse()

        for i in order_copy:
            interactable = self.open_interactables[i]
            interactable.update(self.input.mouse)

        for i in self.all_windows.copy():
            interactable = self.all_windows[i]
            interactable.background_update()

        if "goal" in self.open_interactables:
            if not Tile.in_range_static((0, 0), self.game.player.center_pose(), depth=2):
                self.open_interactables["goal"].close()

    def release_item_drag(self, mouse_pose, origin):
        for i in self.open_interactables:
            interactable = self.open_interactables[i]
            if interactable.mouse_over_window(mouse_pose):
                idx = ((mouse_pose[0]-interactable.x)//interactable.tile_size, (mouse_pose[1]-interactable.y)//interactable.tile_size)
                if idx in interactable.items:
                    return interactable.release_item_drag(idx, origin, origin.manager.get_drag_quantity())
        return False

    def render(self, surface, offset=(0, 0)):
        for name in self.render_order:
            interactable = self.open_interactables[name]
            interactable.render(surface, offset)      
        if self.debug:
            pose = self.cursor.pose()
            self.text.box_render(f"x{pose[0]}y{pose[1]}", surface, (2,2))

    def render_cursor(self, surface, offset=(0, 0)):
        self.cursor.render(surface, offset)  

    def add_item(self, item, quantity=1):
        name = item.name
        for inventory_slot in self.hotbar.items:
            item_check = self.hotbar.items[inventory_slot].get_item()
            if item_check != None and item_check.name == name:
                self.hotbar.items[inventory_slot].add_item(quantity)
                return 
        for inventory_slot in self.inventory.items:
            item_check = self.inventory.items[inventory_slot].get_item()
            if item_check != None and item_check.name == name:
                self.inventory.items[inventory_slot].add_item(quantity)
                return 
        for inventory_slot in self.hotbar.items:
            if self.hotbar.items[inventory_slot].is_empty():
                item.pos = inventory_slot
                self.hotbar.items[inventory_slot].set_item(item, quantity)
                return 
        for inventory_slot in self.inventory.items:
            if self.inventory.items[inventory_slot].is_empty():
                item.pos = inventory_slot
                self.inventory.items[inventory_slot].set_item(item, quantity)
                return 
        
    def remove_item(self):
        interactable = self.manager.get_interactable()
        if interactable:
            interactable.items[interactable.manager.get_selected_tile()].subtract(1)
        else:
            raise InventoryItemManagementError("No interactable is currently selected for item removal.")

    def keypress(self, idx):
        match idx:
            case 17: #R
                selected_item = self.manager.get_selected_item()
                if selected_item != None:
                     selected_item.rotate() 
                     self.interrupt_action()
            case 15: #P
                self.debug = not self.debug
            case 5: #F
                selected_item = self.manager.get_selected_item()
                if selected_item != None:
                    selected_item.flip() 
                    self.interrupt_action()

    def interrupt_action(self):
        self.game.player.action.end(interrupted=True)

    def create_new_structure_info(self, structure):
        x = 250
        pose = ((int)(Constants.screen_width/2 - x + (random() * 50)), 25-(int)(random() * 50))
        StructureInfo(structure.name, structure, self, self.text, pose=pose, size=(x, self.text.paragraph_render(structure.description, x-8) * 8 + 20), draggable=True, exit=True, is_open=True, border_color=((140, 140, 140)))

    def create_new_info(self, molecule):
        x = 275
        pose = ((int)(Constants.screen_width/2 - x + (random() * 50)), 25-(int)(random() * 50))
        self.molecule_catalog.items.append(MoleculeInfo(molecule.name, molecule, self, self.text, pose=pose, size=(x, self.text.paragraph_render(molecule.description, x-8) * 8 + 20), draggable=True, exit=True, is_open=True, border_color=molecule.color))
        Molecule.created_molecules.append(molecule.name)
        self.vocab.add_terms(molecule.vocab)