from typing import Literal

from scripts.entities.entity import PhysicsEntity


class Action():
    """
    The abstract class for an action preformed by an entity \n Arguments:

    1: entity -- Player or PhysicsEntity -- what is preforming the action

    2: Name -- String -- The name of the action preformed

    2: Start -- method -- ran when at the start of the action sequence

    3: Update -- method -- ran periodically while action is being preformed

    4: End -- method -- ran at the end of the action sequence 
        Arguments:
        -- interrupted -- boolean -- True if the action was interrupted
    """
    def __init__(self, entity: PhysicsEntity, name: str,  start: callable[[], bool] | None=None, update: callable[[], bool] | None=None, end: callable[[], bool] | None=None):
        self.m_entity: PhysicsEntity = entity
        self.m_name: str = name
        self.m_start: callable[[], bool] | None = start
        self.m_update: callable[[], bool] | None = update
        self.m_end: callable[[], bool] | None = end

    def start(self) -> bool:
        """
        runs the start method if it exists

        :
        """
        if self.m_start is None:
            return False
        return self.m_start(self)

    def update(self) -> bool:
        """
        runs the start method if it exists
        """
        if self.m_update is None:
            return False
        return self.m_update(self)

    def end(self, interrupted: bool) -> bool:
        """
        runs the start method if it exists
        """
        if self.m_end is None:
            return False
        return self.m_end(self, interrupted)

