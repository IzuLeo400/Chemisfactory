import pygame
from Assets import assets
from scripts.tiles.sources import *
from scripts.tiles.structures.goal import Goal

NEIGHBOR_OFFSETS = {1: [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0),(-1, 1), (0, 1), (1, 1)],
                    2: [(-2, -2), (-2, -1), (-2, 0), (-2, 1), (-2, 2), (-1, 2), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (2, -1), (2, -2), (1, -2), (0, -2), (-1, -2)]}

class Tilemap:
    def __init__(self, game, tile_size=16):
        self.game = game
        self.tile_size = tile_size
        self.tilemap = {}

        self.tilemap[(-2, -3)] = HydrogenSource((-2, -3), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(9, 9)] = HydrogenSource((9, 9), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(-5, -10)] = HydrogenSource((-5, -10), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(8, -2)] = HydrogenSource((8, -2), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(1, 10)] = HydrogenSource((1, 10), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(-6, 5)] = HydrogenSource((-6, 5), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(-2, -1)] = OxygenSource((-2, -1), assets["Tiles"]["Sources"]["OxygenSource"], self.tile_size, game)
        self.tilemap[(3, 4)] = IronSource((3, 4), assets["Tiles"]["Sources"]["IronSource"], self.tile_size, game)
        self.tilemap[(6, -8)] = IronSource((6, -8), assets["Tiles"]["Sources"]["IronSource"], self.tile_size, game)
        self.tilemap[(-12, -11)] = IronSource((-12, -11), assets["Tiles"]["Sources"]["IronSource"], self.tile_size, game)
        self.tilemap[(5, 12)] = IronSource((5, 12), assets["Tiles"]["Sources"]["IronSource"], self.tile_size, game)
        self.tilemap[(-4, 4)] = HydrogenSource((-4, 4), assets["Tiles"]["Sources"]["HydrogenSource"], self.tile_size, game)
        self.tilemap[(4, -4)] = OxygenSource((4, -4), assets["Tiles"]["Sources"]["OxygenSource"], self.tile_size, game)
        self.tilemap[(10, -8)] = OxygenSource((10, -8), assets["Tiles"]["Sources"]["OxygenSource"], self.tile_size, game)
        self.tilemap[(-16, 0)] = OxygenSource((-16, 0), assets["Tiles"]["Sources"]["OxygenSource"], self.tile_size, game)
        self.tilemap[(-12, 4)] = OxygenSource((-12, 4), assets["Tiles"]["Sources"]["OxygenSource"], self.tile_size, game)
        self.tilemap[(0, 0)] = Goal((0, 0), assets["Tiles"]["Structures"]["Goal"], self.game.ui)

    def point_to_loc(self, pos):
        return (int(pos[0] // self.tile_size), int(pos[1] // self.tile_size))

    def loc_to_point(self, loc):
        return (loc[0] * self.tile_size, loc[1] * self.tile_size)

    def tiles_around(self, pos, depth):
        tiles = []
        tile_loc = self.point_to_loc(pos)
        for idx in range(1, depth+1):
            for offset in NEIGHBOR_OFFSETS[idx]:
                check_loc = (tile_loc[0] + offset[0], tile_loc[1] + offset[1])
                if check_loc in self.tilemap:
                    tiles.append(self.tilemap[check_loc])
        return tiles

    def physics_rects_around(self, pos, depth):
        rects = []
        for tile in self.tiles_around(pos, depth):
            if tile is not None and tile.solid:
                rects.append(
                    pygame.Rect(tile.pos[0] * self.tile_size,
                                tile.pos[1] * self.tile_size, self.tile_size,
                                self.tile_size))
        return rects

    def render(self, surface, offset=(0, 0)):
        debug = self.game.ui.debug
        for x in range(offset[0] // self.tile_size,
                       (offset[0] + surface.get_width()) // self.tile_size +
                       1):
            for y in range(
                    offset[1] // self.tile_size,
                (offset[1] + surface.get_height()) // self.tile_size + 1):
                location = (x, y)
                if location in self.tilemap and self.tilemap[location] is not None:
                    self.tilemap[(x, y)].render(surface, offset, debug=debug)

    def update(self):
        for tile in self.tilemap:
            if self.tilemap[tile] != None:
                self.tilemap[tile].update()

    def render_items(self, surface, offset=(0,0)):
        debug = self.game.ui.debug
        for x in range(offset[0] // self.tile_size,
                       (offset[0] + surface.get_width()) // self.tile_size +
                               1):
            for y in range(
                    offset[1] // self.tile_size,
                (offset[1] + surface.get_height()) // self.tile_size + 1):
                location = (x, y)
                if location in self.tilemap and self.tilemap[location] is not None:
                    self.tilemap[(x, y)].render_item(surface, offset, debug=debug)
                    