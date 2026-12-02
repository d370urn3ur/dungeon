from model.interaction import Interaction, Sign

TEST_MAP = [
    [1,1,1,1,1,1,1,1,1,1,1,1,],
    [1,0,1,0,0,0,0,1,1,1,1,1,],
    [1,0,1,1,0,1,0,1,1,1,1,1,],
    [1,0,0,0,0,1,0,0,0,0,0,1,],
    [1,1,1,1,1,1,1,1,1,1,0,1,],
    [1,0,0,0,0,0,0,0,0,0,0,1,],
    [1,1,1,1,1,1,1,1,1,1,1,1,],
]

TEST_INTERACTIONS: dict[tuple[int,int], Interaction] = {
    (1,2): Sign('Dungeon 1', 'Keep going!')
}

class Map:

    def __init__(self, map_data: list[list[int]], interactions: dict[tuple[int,int], Interaction]):
        self.data = map_data
        self.interactions = interactions.copy()