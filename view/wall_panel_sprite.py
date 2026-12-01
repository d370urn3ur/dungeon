from typing import Optional

class WallPanelSprite:

    def __init__(self, img: int, u: int, v: int, w: int, h: int, trans: Optional[int] = None):
        self.img = img
        self.u = u
        self.v = v
        self.w = w
        self.h = h
        self.trans = trans