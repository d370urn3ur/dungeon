from model.camera_segment import CameraSegment
from model.direction import Direction
from model.player import Player
from model.tile_type import TileType
from view.wall_panel import WallPanel
from utils import Rect
import pyxel

class CameraView:

    SKY_H = 26
    GROUND_H = 26

    def __init__(self, rect: Rect, player: Player, map: list[list[int]]):
        self.rect = rect
        self.player = player
        self.map = map
        self.segments = CameraSegment.get_defaults()

    def update(self):
        self._build_segments()

    def draw(self):
        self._draw_skybox()
        self._draw_lev3()
        self._draw_lev2()
        self._draw_lev1()
        self._draw_lev0()

    def _draw_skybox(self):
        pyxel.rect(self.rect.x, self.rect.y, self.rect.w, self.SKY_H, 7)
        pyxel.rect(self.rect.x, self.rect.maxy - self.GROUND_H, self.rect.w, self.GROUND_H, 11)

    def _draw_lev3(self):
        tile = self.segments[CameraSegment.LEV3]
        rect = CameraSegment.LEV3.frame
        match tile:
            case TileType.WALL:
                wp = WallPanel(self.rect.x + rect.x, self.rect.y + rect.y, CameraSegment.LEV3)
                wp.draw()

    def _draw_lev2(self):
        for tile_type in [CameraSegment.LEV2_LSIDE, CameraSegment.LEV2_RSIDE, CameraSegment.LEV2_CEN]:
            tile = self.segments[tile_type]
            rect = tile_type.frame
            match tile:
                case TileType.WALL:
                    wp = WallPanel(self.rect.x + rect.x, self.rect.y + rect.y, tile_type)
                    wp.draw()

    def _draw_lev1(self):
        for tile_type in [CameraSegment.LEV1_LSIDE, CameraSegment.LEV1_RSIDE, CameraSegment.LEV1_CEN]:
            tile = self.segments[tile_type]
            rect = tile_type.frame
            match tile:
                case TileType.WALL:
                    wp = WallPanel(self.rect.x + rect.x, self.rect.y + rect.y, tile_type)
                    wp.draw()

    def _draw_lev0(self):
        for tile_type in [CameraSegment.LEV0_LSIDE, CameraSegment.LEV0_RSIDE]:
            tile = self.segments[tile_type]
            rect = tile_type.frame
            match tile:
                case TileType.WALL:
                    wp = WallPanel(self.rect.x + rect.x, self.rect.y + rect.y, tile_type)
                    wp.draw()

    def _build_segments(self):
        pos = (self.player.x, self.player.y)
        self._build_lev3(pos, self.player.direction)
        self._build_lev2(pos, self.player.direction)
        self._build_lev1(pos, self.player.direction)
        self._build_lev0(pos, self.player.direction)

    def _build_lev3(self, origin: tuple[int,int], dir: Direction):
        self._build_tile_at_segment(
            origin, 
            [ (CameraSegment.LEV3, dir.get_movement(3, 0)) ]
        )

    def _build_lev2(self, origin: tuple[int,int], dir: Direction):
        self._build_tile_at_segment(
            origin, 
            [
                (CameraSegment.LEV2_LSIDE, dir.get_movement(2, -1)),
                (CameraSegment.LEV2_RSIDE, dir.get_movement(2, 1)),
                (CameraSegment.LEV2_CEN, dir.get_movement(2, 0)),
            ]
        )

    def _build_lev1(self, origin: tuple[int,int], dir: Direction):
        self._build_tile_at_segment(
            origin,
            [
                (CameraSegment.LEV1_LSIDE, dir.get_movement(1, -1)),
                (CameraSegment.LEV1_RSIDE, dir.get_movement(1, 1)),
                (CameraSegment.LEV1_CEN, dir.get_movement(1, 0)),
            ]
        )

    def _build_lev0(self, origin: tuple[int,int], dir: Direction):
        self._build_tile_at_segment(
            origin,
            [
                (CameraSegment.LEV0_LSIDE, dir.get_movement(0, -1)),
                (CameraSegment.LEV0_RSIDE, dir.get_movement(0, 1)),
            ]
        )

    def _build_tile_at_segment(self, origin: tuple[int,int], data: list[tuple[CameraSegment,tuple[int,int]]]):
        for key, move in data:
            (x, y) = (origin[0] + move[0], origin[1] + move[1])
            row = self.map[min(max(y, 0), len(self.map) - 1)]
            tile = row[min(max(x, 0), len(row) - 1)]
            self.segments[key] = TileType(tile)

