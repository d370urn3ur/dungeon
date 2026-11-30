from model.tile_type import TileType
from utils import Rect
from enum import Enum, property


class CameraSegment(Enum):
    LEV3 = 0
    LEV2_LSIDE = 1
    LEV2_RSIDE = 2
    LEV2_CEN = 3
    LEV1_LSIDE = 4
    LEV1_RSIDE = 5
    LEV1_CEN = 6
    LEV0_LSIDE = 7
    LEV0_RSIDE = 8

    @property
    def frame(self) -> Rect:
        # NOTE: width ratio is ||-8-|-10-|-8-|-12-|-8-|-10-|-8-||
        match self:
            # Level 3 (Furthest back - balanced 12x12 canvas window)
            case self.LEV3:       return Rect(0, 26, 64, 12)

            # Level 2 (Seams at X=18 and X=46 | Generous 8px side wall asset room)
            case self.LEV2_LSIDE: return Rect(0, 18, 26, 28)
            case self.LEV2_RSIDE: return Rect(38, 18, 26, 28)
            case self.LEV2_CEN:   return Rect(18, 18, 28, 28)

            # Level 1 (Seams at X=8 and X=56 | 10px side walls)
            case self.LEV1_LSIDE: return Rect(0, 8, 18, 48)
            case self.LEV1_RSIDE: return Rect(46, 8, 18, 48)
            case self.LEV1_CEN:   return Rect(8, 8, 48, 48)

            # Level 0 (Closest front - edges at 0 and 64)
            case self.LEV0_LSIDE: return Rect(0, 0, 8, 64)
            case self.LEV0_RSIDE: return Rect(56, 0, 8, 64)

    @classmethod
    def get_defaults(cls) -> dict['CameraSegment', TileType]:
        return {
            cls.LEV3:       TileType.SPACE,
            cls.LEV2_LSIDE: TileType.SPACE,
            cls.LEV2_RSIDE: TileType.SPACE,
            cls.LEV2_CEN:   TileType.SPACE,
            cls.LEV1_LSIDE: TileType.SPACE,
            cls.LEV1_RSIDE: TileType.SPACE,
            cls.LEV1_CEN:   TileType.SPACE,
            cls.LEV0_LSIDE: TileType.SPACE,
            cls.LEV0_RSIDE: TileType.SPACE,
        }