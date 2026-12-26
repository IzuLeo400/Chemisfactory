from scripts.tiles.molecule import Atom, Molecule
from scripts.ui_elements.inventory.interactable import Interactable
from scripts.ui_elements.text import Text
from Assets import assets
from constants import Constants
from scripts.tiles.structures.structure import Structure

class StructureInfo(Interactable):
    def __init__(self, name: str, structure: Structure,  ui, text: Text, pose: tuple[int, int] = (0, 0), size: tuple[int, int] = (0, 0), draggable=False, exit=False, is_open=False, border_color=((30, 30, 30))):
        super().__init__(id=f"{name}_info", ui=ui, assets=assets["UI"]["Inventory"], text=text, tile_size=Constants.tile_size, pose=pose, size=(0, 0), border=(size[0]//2), top_border=(size[1]-size[0]//2), draggable=draggable, exit=exit, is_open=is_open, border_color=border_color)
        self.structure = structure

    def render(self, surface, offset=(0,0)):
        super().render(surface, offset)
        pos = (self.x - self.border + 2, self.y - self.top_border + 2)
        self.structure.render(surface, pos, tilemap=False)

        pos = (pos[0] + self.text.text_length(self.structure.name) + 4, pos[1] + 2)
        self.text.render(self.structure.name, surface, pos, size=2)

        self.text.paragraph_render(self.structure.description, self.border*2, surface, (self.x - self.border + 2, self.y - self.top_border + 20))