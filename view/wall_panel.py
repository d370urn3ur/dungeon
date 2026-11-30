from model.camera_segment import CameraSegment
from model.tile_type import TileType
from utils import Rect
import pyxel

class WallPanel:

    # what segment am I drawing
    # if SIDE, is WALL behind me
    # SPRITES = {
    #     CameraSegment.LEV3: WallPanelSprite(
    #         0, 
    #     ),
    # }

    def __init__(self, rect: Rect, segment: CameraSegment, behind: TileType):
        self.rect = rect
        self.segment = segment
        self.behind = behind

    def draw(self):
        # pyxel.blt(rect.x, rect.y, )
        pass

    # def _sprite(self) -> WallPanelSprite:


class WallPanelSprite:

    def __init__(self, img: int, u: int, v: int, trans: int):
        self.img = img
        self.u = u
        self.v = v
        self.trans = trans