from scripts.tiles.tile import Tile

class Item(Tile):
    def __init__(self, name, pos=(None, None), size=16, animation=None, belt_img=None, solid=False, rotation=0):
        super().__init__(pos, size=size, animation=animation, solid=solid, rotation=rotation)
        self.name = name
        self.belt_img = belt_img
        self.flipped = False

    def render(self, surface, offset=(0, 0), img=None, tilemap=False, debug=False):
        if self.animation != None:
            self.animation.update()
            surface.blit(self.animation.img(), (offset[0], offset[1]))

    def belt_render(self, surface, pos):
        surface.blit(self.belt_img, (pos[0], pos[1]))

    def rotate(self):
        self.rotation = (self.rotation + 90) % 360

    def copy(self):
        return Item(self.name, self.pos, self.size, self.animation, self.belt_img, self.solid, self.rotation)

    def flip(self):
        pass
