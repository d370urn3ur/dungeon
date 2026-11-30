from enum import IntEnum

class Direction(IntEnum):

    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3

    @property
    def compass_markers(self) -> list[str]:
        match self:
            case self.NORTH: return ['NW', 'N', 'NE']
            case self.EAST: return ['NE', 'E', 'SE']
            case self.SOUTH: return ['SE', 'S', 'SW']
            case self.WEST: return ['SW', 'W', 'NW']

    def turn(self, pos: int) -> 'Direction':
        return Direction((self + pos) % len(Direction))

    # NOTE: strafe right = 1, left = -1, none = 0
    def get_movement(self, step: int, strafe: int) -> tuple[int,int]:
        match self:
            case self.NORTH:
                return (strafe, -step)
            case self.EAST:
                return (step, strafe)
            case self.SOUTH:
                return (-strafe, step)
            case self.WEST:
                return (-step, -strafe)