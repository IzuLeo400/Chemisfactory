

from scripts.ui_elements.inventory.interactable import Interactable
from tiles.structures.structure import Structure

class TutorialManager():
    def __init__(self, game):
        self.steps = [
            TutorialStep("Welcome to Chemisfactory, your goal here will be to create molecules and deliver them to the center. To start move with WASD.", self.one),
            TutorialStep("This is a Hydrogen Source, to extract hydrogen from it you must walk up to the source and right click and hold. Different resources have different mining times.", self.one),
        ]
        self.idx = 0
        self.game = game

    def get(self):
        return self.steps[self.idx]

    def one(self):
        return False
        
class TutorialStep():
    def __init__(self, instruction:str, end_trigger, location: tuple[int, int] = (0, 0),   tilemap:bool = True, structure: Structure | None = None):
        self.location = location
        self.instruction = instruction
        self.structure = structure
        self.tilemap = tilemap
        self.end_trigger = end_trigger

class TutorialInfo(Interactable):
    def __init__(self, ui):
        super().__init__("tutorial", ui, ui.assets, ui.text, 16, is_open=True, border_color=(180, 80, 80))
        self.tutorial = TutorialManager(ui.game)
        self.update_border()

    def update(self, mouse):
        super().update(mouse)
        step = self.tutorial.get()
        if step.end_trigger():
            self.tutorial.idx += 1
            self.update_border()
            
    def update_border(self):
        x = 200
        y = 20 + self.text.paragraph_render(self.tutorial.get().instruction, x) * 8
        self.border = (x//2)
        self.top_border = (y-x//2)

    def render(self, surface, offset=(0, 0)):
        super().render(surface)

        pos = (self.x - self.border + 2, self.y - self.top_border + 4)
        self.text.render("Tutorial ", surface, pos, size=2)
        self.text.paragraph_render(self.tutorial.get().instruction, surface, 200-8, (pos[0], pos[1] + 16))
