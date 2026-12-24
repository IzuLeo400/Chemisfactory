

import pygame

from constants import Constants
from scripts.ui_elements.infographic import Infographic
from scripts.ui_elements.mouse import Mouse


class Catalog():
    y = 20
    x = 20
    def __init__(self, items=[], ui=None, tile_size=16):
        self.items: list[Infographic] = items
        self.ui = ui
        self.tile_size = tile_size

    def render(self, surface:pygame.Surface):
        for idx in range(len(self.items)):
            tab = pygame.Surface((50, Catalog.y))
            rect = pygame.Surface((Catalog.x, Catalog.y))
            rect.fill(self.items[idx].molecule.color)
            tab.blit(rect)
            pygame.draw.circle(tab, self.items[idx].molecule.color, (Catalog.x, Catalog.y/2), Catalog.y/2)
            pos = (0, Catalog.y*idx + Constants.screen_height/4 - Catalog.y*len(self.items)/2)
            tab.set_colorkey((0, 0, 0))
            surface.blit(tab, pos)
            self.items[idx].molecule.render(surface, (pos[0] + 10, pos[1] + 2))

    def update(self, mouse: Mouse):
        mouse_pose = mouse.get_pose()
        mouse_pose = (mouse_pose[0]//2, mouse_pose[1]//2)
        if mouse.left_click():
            for idx in range(len(self.items)):
                pos = (0, Catalog.y*idx + Constants.screen_height/4 - Catalog.y*len(self.items)/2)
                if mouse_pose[0] > pos[0] and mouse_pose[0] < pos[0] + Catalog.x + Catalog.y/2:
                    if mouse_pose[1] > pos[1] and mouse_pose[1] < pos[1] + Catalog.y:
                        if self.items[idx].is_open:
                            self.items[idx].close()
                        else: 
                            self.items[idx].open()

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
            