from scripts.ui_elements.interactable import Interactable
from scripts.ui_elements.text import Text
from Assets import assets
from scripts.constants import Constants

class Infographic(Interactable):
    def __init__(self, name: str, ui, text: Text, pose: tuple[int, int] = (0, 0), size: tuple[int, int] = (0, 0), border=1, top_border=1, draggable=False, exit=False, is_open=False, border_color=((30, 30, 30))):
        super().__init__(id=name, ui=ui, assets=assets["UI"]["Inventory"], text=text, tile_size=Constants.tile_size, pose=pose, size=size, border=border, top_border=top_border, draggable=draggable, exit=exit, is_open=is_open, border_color=border_color)