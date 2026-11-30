
from model.direction import Direction

class Player:
    def __init__(self, x: int, y: int, direction: Direction):
        self.x, self.y = x,y
        self.direction = direction