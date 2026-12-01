from enum import Enum, auto

class GameState(Enum):
    EXPLORE = auto()
    INTERACT = auto()
    COMBAT = auto()