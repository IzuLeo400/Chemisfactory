import pygame

from constants import Constants
from scripts.ui_elements.infos.molecule_info import MoleculeInfo
from scripts.ui_elements.mouse import Mouse
from Assets import assets


class Catalog():
    y = 20
    x = 20
    def __init__(self, ui, vocab, items=[],  tile_size=16):
        self.items: list[MoleculeInfo] = items
        self.ui = ui
        self.tile_size = tile_size
        self.vocab = vocab

    def render(self, surface:pygame.Surface, offset=(0,0)):
        idx = 0
        for idx in range(len(self.items)):
            pos = (0, Catalog.y*idx + Constants.screen_height/4 - Catalog.y*len(self.items)/2)
            self.render_tab(surface, self.items[idx].molecule.color, pos)
            self.items[idx].molecule.render(surface, (pos[0] + 10, pos[1] + 2))

        if len(self.vocab.terms) > 0:
            pos = (0, Catalog.y*(idx+1) + Constants.screen_height/4 - Catalog.y*len(self.items)/2)
            self.render_tab(surface, ((190, 100, 0)), pos)
            surface.blit(assets["UI"]["V"], (pos[0] + 10, pos[1] + 2))

    def render_tab(self, surface, color, pos):
        tab = pygame.Surface((50, Catalog.y))
        rect = pygame.Surface((Catalog.x, Catalog.y))
        rect.fill(color)
        tab.blit(rect)
        pygame.draw.circle(tab, color, (Catalog.x, Catalog.y/2), Catalog.y/2)
        tab.set_colorkey((0, 0, 0))
        surface.blit(tab, pos)

    def update(self, mouse: Mouse):
        mouse_pose = mouse.get_pose()
        mouse_pose = (mouse_pose[0]//2, mouse_pose[1]//2)
        if mouse.left_click():
            idx = 0
            for idx in range(len(self.items)):
                if self.mouse_over_tab(mouse_pose, idx):
                    self.items[idx].toggle()
            if self.mouse_over_tab(mouse_pose, idx+1):
                self.vocab.toggle()

    def mouse_over_tab(self, mouse_pose, idx):
        pos = (0, Catalog.y*idx + Constants.screen_height/4 - Catalog.y*len(self.items)/2)
        if mouse_pose[0] > pos[0] and mouse_pose[0] < pos[0] + Catalog.x + Catalog.y/2:
            if mouse_pose[1] > pos[1] and mouse_pose[1] < pos[1] + Catalog.y:
                return True

    def background_update(self):
        pass

    def mouse_over_window(self, mouse_pose):
        for idx in range(len(self.items)):
            pos = (0, Catalog.y*idx + Constants.screen_height/4 - Catalog.y*len(self.items)/2)
            if mouse_pose[0] > pos[0] and mouse_pose[0] < pos[0] + Catalog.x + Catalog.y/2:
                if mouse_pose[1] > pos[1] and mouse_pose[1] < pos[1] + Catalog.y:
                    return True
        return False

    def release_item_drag(self, idx, interactable, quantity) -> bool:
        return False
            