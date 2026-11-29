import math

import pygame

from scripts.tiles.sources import Source
from scripts.tiles.structures.structure import Structure


class Cursor:
  def __init__(self, ui, mouse, img, tile_size):
    self.arrow_img = ui.game.assets["UI"]["Arrow"]
    self.ui = ui
    self.mouse = mouse
    self.img = img
    self.tile_size = tile_size
    self.x = 0
    self.y = 0

  def pose(self) -> tuple[int, int]:
    return (self.x, self.y)
  
  def mouse_click(self) -> str:
    if self.mouse.left_click():
      return  "left"
    if self.mouse.right_click():
      return "right"
    if self.mouse.middle_click():
      return "middle"
    return ""

  def update(self, offset=(0, 0)):
    mouse_pose = self.mouse.get_pose()
    mouse_pose = (mouse_pose[0]//2, mouse_pose[1]//2)
    if not self.ui.game.player.action.m_name == "Build" and not self.ui.game.player.action.m_name == "Mine":
      self.x = (mouse_pose[0] + offset[0]) // self.tile_size
      self.y = (mouse_pose[1] + offset[1]) // self.tile_size
    
  def render(self, surface, offset=(0, 0)):
    if not self.mouse.over_ui():
      x = self.x * self.tile_size - offset[0]
      y = self.y * self.tile_size - offset[1]
      selected_item = self.ui.manager.get_selected_item()
      tilemap = self.ui.game.tilemap.tilemap
      hover_tile = None
      if (self.x, self.y) in tilemap:
        hover_tile = tilemap[(self.x, self.y)]
      if hover_tile is not None and ((issubclass(hover_tile.__class__, Structure) or issubclass(hover_tile.__class__, Source) and hover_tile.mining)):
          if issubclass(hover_tile.__class__, Source):
            structure = hover_tile.miner
          else:
            structure = hover_tile
          structure.io.update_rotation(structure.rotation)

          for input in structure.io.inputs:
            r = math.degrees(math.atan2(input[0], input[1]))
            surface.blit(pygame.transform.rotate(self.arrow_img, -r), (x + math.cos(math.radians(r)) * self.tile_size, 
                                                                       y - math.sin(math.radians(r)) * self.tile_size))
          for output in structure.io.outputs:
            r = math.degrees(math.atan2(output[0], output[1]))
            surface.blit(pygame.transform.rotate(self.arrow_img, r), (x + math.cos(math.radians(r)) * self.tile_size, 
                                                                      y - math.sin(math.radians(r)) * self.tile_size))
            
      elif selected_item != None and issubclass(selected_item.__class__, Structure):
        structure = selected_item
        structure.io.update_rotation(structure.rotation)

        surface.blit(pygame.transform.rotate(selected_item.animation.img(), structure.rotation), (x, y))
        for input in structure.io.inputs:
          r = math.degrees(math.atan2(input[0], input[1]))
          surface.blit(pygame.transform.rotate(self.arrow_img, -r), (x + math.cos(math.radians(r)) * self.tile_size, 
                                                                     y - math.sin(math.radians(r)) * self.tile_size))
        for output in structure.io.outputs:
          r = math.degrees(math.atan2(output[0], output[1]))
          surface.blit(pygame.transform.rotate(self.arrow_img, r), (x + math.cos(math.radians(r)) * self.tile_size, 
                                                                    y - math.sin(math.radians(r)) * self.tile_size))
      surface.blit(self.img, (x, y))

class Mouse:
  def __init__(self):
    pygame.mouse.set_cursor(*pygame.cursors.diamond)
    #mouse buttons        left, middle, right 
    self.mouse_pressed = (False, False, False)
    self.last_mouse_pressed = (False, False, False)
    self.used = False
    self.hover = ""

  def update(self):
    self.last_mouse_pressed = self.mouse_pressed
    self.mouse_pressed = self.get_pressed()
    self.used = False
    self.hover = ""

  def over_ui(self) -> bool:
    if self.hover == "ui":
      return True
    return False

  def left_click(self) -> bool:
    if (not self.last_mouse_pressed[0]) and self.mouse_pressed[0] and not self.used:
      return True
    return False
  
  def left_pressed(self) -> bool:
    return self.get_pressed()[0]
      
  def right_click(self) -> bool:
    if (not self.last_mouse_pressed[2]) and self.mouse_pressed[2] and not self.used:
      return True
    return False
  
  def right_pressed(self) -> bool:
    return self.get_pressed()[2]

  def middle_click(self) -> bool:
    if (not self.last_mouse_pressed[1]) and self.mouse_pressed[1] and not self.used:
      return True
    return False
  
  def middle_pressed(self) -> bool:
    return self.get_pressed()[1]

  def get_pose(self) -> tuple[int, int]:
    return pygame.mouse.get_pos()
  
  def get_pressed(self) -> tuple[bool, bool, bool]:
    return pygame.mouse.get_pressed()
  
  def click_used(self):
    self.used = True

  def get_click_used(self) -> bool:
    return self.used

  def hover_over_ui(self):
    self.hover = "ui"