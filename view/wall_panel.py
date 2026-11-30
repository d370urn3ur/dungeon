from model.camera_segment import CameraSegment
from model.tile_type import TileType
from utils import Rect
from typing import Optional
import pyxel

class WallPanelSprite:

    def __init__(self, img: int, u: int, v: int, w: int, h: int, trans: Optional[int] = None):
        self.img = img
        self.u = u
        self.v = v
        self.w = w
        self.h = h
        self.trans = trans

class WallPanel:

    SPRITES = {
        CameraSegment.LEV3: WallPanelSprite(
            0, 0, 152, 64, 12, 0
        ),
        CameraSegment.LEV2_LSIDE: WallPanelSprite(
            0, 0, 122, 26, 28, 0
        ),
        CameraSegment.LEV2_CEN: WallPanelSprite(
            0, 28, 122, 28, 28, 0
        ),
        CameraSegment.LEV2_RSIDE: WallPanelSprite(
            0, 0, 122, -26, 28, 0
        ),
        CameraSegment.LEV1_LSIDE: WallPanelSprite(
            0, 0, 64, 18, 48, 0
        ),
        CameraSegment.LEV1_CEN: WallPanelSprite(
            0, 19, 64, 48, 48, 0
        ),
        CameraSegment.LEV1_RSIDE: WallPanelSprite(
            0, 0, 64, -18, 48, 0
        ),
        CameraSegment.LEV0_LSIDE: WallPanelSprite(
            0, 0, 0, 8, 64, 0
        ),
        CameraSegment.LEV0_RSIDE: WallPanelSprite(
            0, 0, 0, -8, 64, 0
        )
    }

    def __init__(self, x: int, y: int, segment: CameraSegment):
        self.x, self.y = x,y
        self.segment = segment

    def draw(self):
        sprite = self.SPRITES[self.segment]
        pyxel.blt(
            self.x, self.y,
            sprite.img, sprite.u, sprite.v,
            sprite.w, sprite.h,
            sprite.trans
        )