

import pygame

from scripts.ui_elements.inventory.interactable import Interactable
from scripts.tiles.structures.structure import Structure

class TutorialManager():
    def __init__(self, game, ui):
        self.steps = [
            TutorialStep("Welcome to Chemisfactory. To start move with WASD.", self.one),
            TutorialStep("This is a Hydrogen Source, to extract hydrogen from it you must walk up to the source and right click and hold. Different resources have different mining times.", self.two, (-4,4), True),
            TutorialStep("Once extracted deliver the resources to the center by walking to it, left clicking it to open its inventory, and then dragging in the appropriate resources into it.", self.standard, (0, 0), True),
            TutorialStep("Completing tasks will reward you will buildings you can use to automate different processes. You also have gained access to the catalog, you can click on the tabs to learn about different molecules you have created. TIP; you can drag around most pop up windows!", self.standard),
            TutorialStep("You can select the buildings in the hotbar with the mouse or number keys. Belts (in slots 1 and 2) are built on empty spaces. Miners (slot 3) are built on a source. Build selected structures with a left click. Press R to rotate buildings. Press F to flip certain buildings horizontally (like the turn belt). For this next task try to deliver the resources to the center using the belts and miners. Connect inputs and outputs and watch the items on their way to the center. TIP; if you click on buildings with the middle mouse button in your inventory or on the map you can pull up information about the building!", self.standard),
            TutorialStep("You have unlocked the Bonder, by sticking atoms together you can make new cool molecules. TIP; you can deconstruct buildings with a right click", self.six),
            TutorialStep("You have unlocked the vocabulary tab in the catalog, open it up for those fancy chemistry words in all caps", self.standard),
            TutorialStep("The tutorial has determined you are competent enough to no longer need a tutorial so best of luck. TIP; if you didnt know you actually have an inventory, click tab and drag it about. Its not acutally that useful though ;)", self.standard),
            
        ]
        self.idx = 0
        self.game = game
        self.current_task = 0
        self.task_manager = None

    def get(self):
        return self.steps[self.idx]

    def no(self):
        return False

    def one(self):
        return self.game.player.last_action == "Walk"

    def two(self):
        return not self.game.ui.hotbar.items[(0, 0)].is_empty()

    def six(self):
        return len(self.game.ui.vocab.terms) > 0
    
    def standard(self):
        return self.current_task != self.task_manager.task_idx # type: ignore
        
class TutorialStep():
    def __init__(self, instruction:str, end_trigger, location: tuple[int, int] | tuple[None, None] = (None, None),   tilemap:bool = False, structure: Structure | None = None):
        self.location = location
        self.instruction = instruction
        self.structure = structure
        self.tilemap = tilemap
        self.end_trigger = end_trigger

class TutorialInfo(Interactable):
    x = 200
    y = 20
    def __init__(self, ui):
        super().__init__("tutorial", ui, ui.assets, ui.text, 16, pose=(TutorialInfo.x//2 + 20, 20), is_open=True, border_color=(180, 80, 80))
        self.tutorial = TutorialManager(ui.game, ui)
        self.update_border(self.top_border)

    def update(self, mouse):
        super().update(mouse)
        step = self.tutorial.get()
        if step.end_trigger():
            self.tutorial.idx += 1
            self.tutorial.current_task = self.tutorial.task_manager.task_idx # type: ignore
            if self.tutorial.idx >= len(self.tutorial.steps):
                self.delete()
                return
            step = self.tutorial.get()
            self.update_border(self.top_border)
            
    def update_border(self, last_top_border):
        TutorialInfo.x = 200
        TutorialInfo.y = 20 + self.text.paragraph_render(self.tutorial.get().instruction, TutorialInfo.x-8) * 8
        self.border = (TutorialInfo.x//2)
        self.top_border = (TutorialInfo.y - TutorialInfo.x//2)
        if self.top_border != last_top_border:
            self.y += self.top_border - last_top_border 
            self.limit_window_drag()

    def render(self, surface, offset=(0, 0)):
        step = self.tutorial.get()
        if step.tilemap:
            loc = (step.location[0] * 16 - offset[0], step.location[1] * 16 - offset[1] - 16) # type: ignore
            self.x = loc[0] + TutorialInfo.x // 2 - (TutorialInfo.x// 4) * 3 
            self.y = loc[1] + (TutorialInfo.y - TutorialInfo.x//2) - TutorialInfo.y 
            pygame.draw.polygon(surface, self.border_color, [loc, (loc[0] + 16, loc[1]), [loc[0] + 8, loc[1] + 8]])
            
        super().render(surface)
        
        pos = (self.x - self.border + 2, self.y - self.top_border + 4) # type: ignore
        self.text.render("Tutorial ", surface, pos, size=2)
        self.text.paragraph_render(self.tutorial.get().instruction, TutorialInfo.x-8, surface, (pos[0], pos[1] + 16))
