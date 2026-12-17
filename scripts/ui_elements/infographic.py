from scripts.tiles.molecule import Atom, Molecule
from scripts.ui_elements.interactable import Interactable
from scripts.ui_elements.text import Text
from Assets import assets
from scripts.constants import Constants

class Infographic(Interactable):
    def __init__(self, name: str, molecule: Molecule,  ui, text: Text, pose: tuple[int, int] = (0, 0), size: tuple[int, int] = (0, 0), draggable=False, exit=False, is_open=False, border_color=((30, 30, 30))):
        super().__init__(id=name, ui=ui, assets=assets["UI"]["Inventory"], text=text, tile_size=Constants.tile_size, pose=pose, size=(0, 0), border=(size[0]//2), top_border=(size[1]-size[0]//2), draggable=draggable, exit=exit, is_open=is_open, border_color=border_color)
        self.molecule = molecule

    def render(self, surface):
        super().render(surface)
        self.text.render(self.id, surface, (self.x - self.border + 2, self.y - self.top_border + 2), size=2)
        self.text.paragraph_render(self.molecule.description, surface, (self.x - self.border + 2, self.y - self.top_border + 2 + 14), self.border)