from model.direction import Direction
from model.player import Player
from model.tile_type import TileType
from model.map import Map
from utils import Rect
import pyxel
from view.compass import Compass

class MapView:

    TILE_SIZE = 8
    SEG_W = 8
    SEG_H = 7

    def __init__(self, rect: Rect, map: Map, player: Player):
        self.rect = rect
        self.map = map
        self.player = player
        self.compass = Compass(Rect(rect.x, rect.y, rect.w, 8), player)
        self.segment_offset = (0,0)
        self.current_segment = []
        self._set_current_segment(self.player.x, self.player.y)

    def update(self):
        self._set_current_segment(self.player.x, self.player.y)
        self.compass.update()

    def draw(self):
        x,y = self.rect.x, self.rect.y + self.TILE_SIZE
        for (idx, row) in enumerate(self.current_segment):
            for (jdx, tile) in enumerate(row):
                has_player = (jdx, idx) == self._get_player_tile()
                match tile:
                    case TileType.SPACE:
                        self._draw_space(x, y, has_player)
                    case TileType.WALL:
                        self._draw_wall(x, y)
                x += self.TILE_SIZE
            x = self.rect.x
            y += self.TILE_SIZE
        self.compass.draw()

    def animate_turn(self, old_dir: Direction, new_dir: Direction, rotation: int):
        self.compass.animate_turn(old_dir, new_dir, rotation)

    def _draw_space(self, x: int, y: int, has_player: bool):
        t_size = self.TILE_SIZE - 2
        pyxel.rectb(x + 1, y + 1, t_size, t_size, 5)
        if has_player:
            rotation = 0
            match self.player.direction:
                case Direction.EAST:
                    rotation = 90
                case Direction.SOUTH:
                    rotation = 180
                case Direction.WEST:
                    rotation = 270
            pyxel.blt(x, y, 0, 8, 0, self.TILE_SIZE, self.TILE_SIZE, 0, rotation)

    def _draw_wall(self, x: int, y: int):
        t_size = self.TILE_SIZE - 2
        pyxel.rect(x + 1, y + 1, t_size, t_size, 9)

    def _draw_door(self, x: int, y: int):
        t_size = self.TILE_SIZE - 2
        pyxel.rect(x + 1, y + 1, t_size, t_size, 8)

    def _get_player_tile(self) -> tuple[int,int]:
        return (
            self.player.x % self.SEG_W,
            self.player.y % self.SEG_H
        )

    def _set_current_segment(self, x: int, y: int):
        seg_off_x = x // self.SEG_W
        seg_off_y = y // self.SEG_H
        if self.segment_offset == (seg_off_x, seg_off_y) and len(self.current_segment) > 0:
            return
        self.segment_offset = (seg_off_x, seg_off_y)
        self.current_segment = []
        seg_x = seg_off_x * self.SEG_W
        seg_y = seg_off_y * self.SEG_H
        for row in self.map.data[seg_y:seg_y + self.SEG_H]:
            self.current_segment.append(
                row[seg_x:seg_x+self.SEG_W]
            )