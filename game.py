import pygame

from constants import Constants

#Initialize pygame before imports to avoid errors with pygame.Surface() in the imported files
pygame.init()
pygame.display.set_caption("Chemisfactory")
screen = pygame.display.set_mode((Constants.screen_width, Constants.screen_height))
display = pygame.Surface((Constants.display_width, Constants.display_height))

from scripts.tiles.molecule import *
from scripts.tiles.structures.bonder import Bonder
from scripts.tiles.structures.belt import Belt, BeltMerger, BeltSplitter, BeltTurn
from scripts.tiles.structures.miner import Miner
from scripts.tiles.structures.storage import Storage
from scripts.ui_elements.inputs import Input
from scripts.ui_elements.mouse import Mouse
from scripts.entities.player import Player
from scripts.tiles.tilemap import Tilemap
from scripts.sprites import AnimationManager, load_image, load_images, Animation, load_tile_sheet
from scripts.ui_elements.ui import UI
from Assets import assets
from scripts.ui_elements.text import Text

class Game:
    def __init__(self):
        self.screen = screen
        self.display = display

        pygame.mixer.init()
        BackgroundMusic = pygame.mixer.Sound("assets/Music/cool_space_dystopia.wav")
        BackgroundMusic.set_volume(0.8)
        #BackgroundMusic.play(-1)

        self.clock = pygame.time.Clock()

        self.tilemap = Tilemap(self)

        self.scroll = [-Constants.screen_width/4 + Constants.tile_size/2, -Constants.screen_height/4 + Constants.tile_size]

        self.mouse = Mouse()

        self.input = Input(self.mouse)

        self.ui = UI(self, assets["UI"], self.input, Constants.inventory_tile_size)
        Text.load_alphabet()

        self.animationManager = AnimationManager(assets)

        self.ui.hotbar.items[(0, 0)].set_item(Miner((0, 0), Constants.tile_size, assets["Tiles"]["Structures"]["Miner"]), 9)
        self.ui.hotbar.items[(1, 0)].set_item(Belt((0, 0), Constants.tile_size, assets["Tiles"]["Structures"]["Belt"], self.ui), 61)
        self.ui.hotbar.items[(4, 0)].set_item(BeltTurn((0, 0), Constants.tile_size, assets["Tiles"]["Structures"]["BeltLeft"], self.ui), 7)
        self.ui.hotbar.items[(3, 0)].set_item(BeltSplitter((0,0), assets["Tiles"]["Structures"]["BeltSplitter"], self.ui), 5)
        self.ui.hotbar.items[(5, 0)].set_item(BeltMerger((0,0), assets["Tiles"]["Structures"]["BeltMerger"], self.ui), 5)
        self.ui.hotbar.items[(2, 0)].set_item(Bonder((0, 0), animation=assets["Tiles"]["Structures"]["Bonder"], ui=self.ui), 4)
        self.ui.hotbar.items[(6, 0)].set_item(Storage((0, 0), assets["Tiles"]["Structures"]["Storage"], self.ui), 2)

        self.player = Player(self, (0, 0), (6, 6), (13, 16))

        #self.ui.create_new_info(FerrylIon())
        
    def run(self):
        while True:
            self.game_loop()

    def game_loop(self):
        self.display.blit(assets["Background"], (0, 0))

        self.input.update()

        self.player.update_movement(self.input.movement)

        self.scroll[0] += (self.player.rect().centerx -
                           self.display.get_width() / 2 - self.scroll[0]) / 20
        self.scroll[1] += (self.player.rect().centery -
                           self.display.get_height() / 2 - self.scroll[1]) / 20
        render_scroll = (int(self.scroll[0]), int(self.scroll[1]))

        self.ui.update(render_scroll)
        
        self.player.update_actions()

        self.tilemap.update()

        self.animationManager.update()

        self.tilemap.render(self.display, render_scroll)
        self.tilemap.render_items(self.display, render_scroll)
        self.ui.render_cursor(self.display, render_scroll)
        self.player.render(self.display, render_scroll)
        self.ui.render(self.display)

        self.screen.blit(
            pygame.transform.scale(self.display, self.screen.get_size()),
            (0, 0))
        pygame.display.update()
        self.clock.tick(60)

Game().run()