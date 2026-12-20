from scripts.constants import Constants
from scripts.entities.action import Action
from scripts.entities.player import Player
from scripts.entities.player_actions.progress_action import ProgressAction
from scripts.tiles.item import Item
from scripts.tiles.structures.structure import Structure
from scripts.tiles.tile import Tile
from scripts.ui_elements.ui import UI
from scripts.ui_elements.uninteractable import unInteractable
from scripts.tiles.sources import Source
from scripts.exceptions.CustomErrors import StructureManagementError

class Build(ProgressAction):
    """
    The action of building structures

    :param player: -- Player -- the player performing the action
    :param ui: -- UI -- The UI for the whole game to make and destroy the ui elements accompanying the building
    """
    def __init__(self, player: Player, ui: UI):
        super().__init__(player, "Build", ui)
        
    def set_action_item(self, structure: Structure) -> bool:
        """
        Sets the structure and speeds and difficulty of the build action

        :param structure: -- Structure -- the structure being built (from the inventory)

        :return success: -- Boolean -- if the method was successful (structure is defined)
        """
        self.structure = structure
        if structure != None:
            self.speed = structure.build_speed 
            self.difficulty = structure.build_difficulty 
            return True
        return False

    def start(self) -> bool:
        if self.structure != None and not (self.structure.solid and Tile.in_range_static(self.location, self.m_entity.center_pose(), depth=1)):
            return super().start()
        else:
            self.end(True)
            return False

    def end(self, interrupted: bool):
        if not interrupted:
            if self.structure != None:
                tilemap = self.m_entity.tilemap.tilemap
                if self.source != None:
                    self.structure.pos = self.location
                    if (self.source.add_miner(self.structure.copy())):
                        assert self.source.miner is not None
                        self.source.miner.update_io(tilemap)
                        self.ui.remove_item()
                        
                    else:
                        raise StructureManagementError("Failed to assign Structure to Source \n Possibly already a Structure on the Source")
                else:
                    structure = self.structure.copy()
                    structure.pos = self.location
                    tilemap[self.location] = structure
                    tilemap[self.location].update_io(tilemap)
                    self.ui.remove_item()
                self.m_entity.action_trigger = "Cancel"
                return super().end(False)
            else:
                raise StructureManagementError("Build action structure is None")
        else:
            return super().end(True)
        