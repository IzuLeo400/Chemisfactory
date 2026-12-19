

import pygame

from scripts.constants import Constants


class Catalog():
    def __init__(self, items=[]):
        self.items = items

    def render(self, surface:pygame.Surface):
        for idx in range(len(self.items)):
            y = 20
            x = 20
            tab = pygame.Surface((50, y))
            rect = pygame.Surface((x, y))
            rect.fill(self.items[idx].color)
            tab.blit(rect)
            pygame.draw.circle(tab, self.items[idx].color, (x, y/2), y/2)
            pos = (0, y*idx + Constants.screen_height/4 - y*len(self.items)/2)
            tab.set_colorkey((0, 0, 0))
            surface.blit(tab, pos)
            self.items[idx].render(surface, (pos[0] + 10, pos[1] + 2))