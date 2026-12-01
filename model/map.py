from model.interaction import Interaction

TEST_MAP = [
    [1,1,1,1,1,1,1,1,1,1,1,1,],
    [1,0,1,0,0,0,0,1,1,1,1,1,],
    [1,0,1,1,0,1,0,1,1,1,1,1,],
    [1,0,0,0,0,1,0,0,0,0,0,1,],
    [1,1,1,1,1,1,1,1,1,1,0,1,],
    [1,0,0,0,0,0,0,0,0,0,0,1,],
    [1,1,1,1,1,1,1,1,1,1,1,1,],
]

TEST_INTERACTIONS = []

class Map:

    def __init__(self, map_data: list[list[int]], interactions: list[Interaction]):
        self.data = map_data
        self.interactions = interactions.copy()