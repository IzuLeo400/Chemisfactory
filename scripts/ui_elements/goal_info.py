from constants import Constants
from ui_elements.uninteractable import unInteractable


class GoalInfo(unInteractable):
    def __init__(self, ui, tile_size=16):
        super().__init__("goal_info", ui, None, tile_size, pose=(0, 10), is_open=True, border_color=((160, 160, 90)))

    def render(self, surface, offset=(0,0)):
        #update border
        super().render(surface)
        #render tasks and rewards