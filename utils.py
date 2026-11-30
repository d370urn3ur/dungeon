from typing import Optional

class Rect:

    def __init__(
        self, 
        x: int = 0, y: int = 0, 
        w: int = 0, h: int = 0, 
        origin: Optional[tuple[int,int]] = None, 
        size: Optional[tuple[int,int]] = None
    ):
        self.x, self.y = x,y
        self.w, self.h = w,h
        if origin:
            self.x,self.y = origin
        else:
            origin = (self.x, self.y)
        if size:
            self.w,self.h = size
        else:
            size = (self.w, self.h)

    def __str__(self):
        return f'({self.x},{self.y}) ({self.w},{self.h})'

    @property
    def minx(self) -> int:
        return self.x

    @property
    def midx(self) -> int:
        return self.x + (self.w // 2)

    @property
    def maxx(self) -> int:
        return self.x + self.w

    @property
    def miny(self) -> int:
        return self.y

    @property
    def midy(self) -> int:
        return self.y + (self.h // 2)

    @property
    def maxy(self) -> int:
        return self.y + self.h
