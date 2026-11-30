from utils import Rect
import pyxel

class ControlsView:
    def __init__(self, rect: Rect):
        self.rect = rect

    def draw(self):
        pyxel.rectb(self.rect.x, self.rect.y, self.rect.w, self.rect.h, 11)