from scripts.ui_elements.inventory.interactable import Interactable
from Assets import assets
from scripts.tiles.molecule import VocabDefinitions


class Vocab(Interactable):
    def __init__(self, ui):
        super().__init__("vocab", ui, assets["UI"]["Inventory"], ui.text, 16, (150, 40), exit=True, border_color=((190, 100, 0)), is_open=False)
        self.terms = []
        self.last_top_border = self.top_border

    def render(self, surface, offset=(0, 0)):
        #update border size
        x = 200
        y = 12 + 4 #Title size + border 
        for term in self.terms:
            y += (self.text.paragraph_render(VocabDefinitions[term], x-8) + 2) * 8
        self.border = (x//2)
        self.top_border = (y-x//2)
        if self.top_border != self.last_top_border:
            self.y += self.top_border - self.last_top_border 
            self.limit_window_drag()
        self.last_top_border = self.top_border
        super().render(surface)
        #render text
        pos = (self.x - self.border + 2, self.y - self.top_border + 4)
        y = 0
        self.text.render("Vocab", surface, pos, size=2)
        for idx in range(len(self.terms)):
            pos = (self.x - self.border + 2, self.y - self.top_border + 20 + y)
            self.text.render(self.terms[idx] + ";", surface, pos)
            y += (self.text.paragraph_render(VocabDefinitions[self.terms[idx]], (x-8), surface, (pos[0], pos[1] + 10)) + 2) * 8

    def add_terms(self, terms):
        for term in terms:
            if term not in self.terms:
                self.terms.append(term)
        