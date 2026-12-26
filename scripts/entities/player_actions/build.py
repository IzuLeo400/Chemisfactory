from constants import Constants
from scripts.entities.action import Action
from scripts.entities.player_actions.progress_action import ProgressAction
from scripts.tiles.item import Item
from scripts.tiles.structures.structure import Structure
from scripts.tiles.tile import Tile
from scripts.ui_elements.inventory.uninteractable import unInteractable
from scripts.tiles.sources import Source
from scripts.exceptions.CustomErrors import StructureManagementError

class Build(ProgressAction):
    """
    The action of building structures

    :param player: -- Player -- the player performing the action
    :param ui: -- UI -- The UI for the whole game to make and destroy the ui elements accompanying the building
    """
    def __init__(self, player, ui):
        super().__init__(player, "Build", ui)
        
    
    def set_action_item(self, structure):
        self.structure = structure
        if structure != None:
            self.speed = structure.build_speed 
            self.difficulty = structure.build_difficulty 
            return True
        return False

    def start(self) -> bool:
        if self.structure != None:
            return super().start()
        else:
            self.end(True)
            return False
        

    def end(self, interrupted):
        if not interrupted:
            if self.structure != None:
                tilemap = self.m_entity.tilemap.tilemap
                if self.source != None:
                    self.structure.pos = self.location
                    if (self.source.add_miner(self.structure.copy())):
                        assert self.source.miner is not None
                        self.source.miner.update_io(tilemap)
                        #print(f"miner output: {self.source.miner.io.outputs}")
                        self.ui.remove_item()
                        
                    else:
                        raise StructureManagementError("Failed to assign Structure to Source \n Possibly already a Structure on the Source")
                else:
                    self.structure.pos = self.location
                    structure = self.structure.copy()
                    tilemap[self.location] = structure
                    tilemap[self.location].update_io(tilemap)
                    self.ui.remove_item()
                    #print("position: ", self.location)
                    #print("inputs:", tilemap[self.location].io.inputs)
                    #for input in tilemap[self.location].io.inputs:
                    #    if tilemap[self.location].io.inputs[input] != None:
                    #        print(tilemap[self.location].io.inputs[input].io.outputs)
                    #print("outputs:", tilemap[self.location].io.outputs)
                    #for output in tilemap[self.location].io.outputs:
                    #    if tilemap[self.location].io.outputs[output] != None:
                    #        print(tilemap[self.location].io.outputs[output].io.inputs)
                    #print("connected: ", tilemap[self.location].io.connected)
                self.m_entity.action_trigger = "Cancel"
                self.m_entity.last_action = f"Build_{self.structure.name}"
                #Action Successful
                return super().end(False)
            else:
                raise StructureManagementError("Build action structure is None")
        else:
            #Action is interrupted through regular means
            return super().end(True)
        