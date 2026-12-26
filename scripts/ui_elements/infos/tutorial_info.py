

from scripts.ui_elements.inventory.interactable import Interactable
from tiles.structures.structure import Structure

class TutorialStep():
    def __init__(self, location: tuple[int, int], instruction:str, tilemap:bool = True, structure: Structure | None = None):
        self.location = location
        self.instruction = instruction
        self.structure = structure
        self.tilemap = tilemap

class TutorialInfo(Interactable):
    def __init__(self, ui):
        super().__init__("tutorial", ui, ui.assets, ui.text, 16, is_open=True, border_color=(180, 80, 80))
