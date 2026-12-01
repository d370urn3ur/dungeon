from model.camera_segment import CameraSegment
from model.player import Player
from model.tile_type import TileType
from model.map import Map
from view.wall_panel_sprite import WallPanelSprite
from utils import Rect
import pyxel

class CameraView:

    SKY_H = 26
    GROUND_H = 26

    LAYER_MAPPINGS = {
        3: [ (CameraSegment.LEV3, (3,0)) ],
        2: [ 
            (CameraSegment.LEV2_LSIDE, (2, -1)), 
            (CameraSegment.LEV2_RSIDE, (2, 1)), 
            (CameraSegment.LEV2_CEN, (2, 0)) 
        ],
        1: [
            (CameraSegment.LEV1_LSIDE, (1, -1)),
            (CameraSegment.LEV1_RSIDE, (1, 1)),
            (CameraSegment.LEV1_CEN, (1, 0)),
        ],
        0: [
            (CameraSegment.LEV0_LSIDE, (0, -1)),
            (CameraSegment.LEV0_RSIDE, (0, 1)),
        ]
    }

    SPRITES = {
        CameraSegment.LEV3:         WallPanelSprite(0, 0,  152, 64,  12, 0),
        CameraSegment.LEV2_LSIDE:   WallPanelSprite(0, 0,  122, 26,  28, 0),
        CameraSegment.LEV2_CEN:     WallPanelSprite(0, 28, 122, 28,  28, 0),
        CameraSegment.LEV2_RSIDE:   WallPanelSprite(0, 0,  122, -26, 28, 0),
        CameraSegment.LEV1_LSIDE:   WallPanelSprite(0, 0,  64,  18,  48, 0),
        CameraSegment.LEV1_CEN:     WallPanelSprite(0, 19, 64,  48,  48, 0),
        CameraSegment.LEV1_RSIDE:   WallPanelSprite(0, 0,  64,  -18, 48, 0),
        CameraSegment.LEV0_LSIDE:   WallPanelSprite(0, 0,  0,   8,   64, 0),
        CameraSegment.LEV0_RSIDE:   WallPanelSprite(0, 0,  0,   -8,  64, 0)
    }

    def __init__(self, rect: Rect, player: Player, map: Map):
        self.rect = rect
        self.player = player
        self.map = map
        self.segments = CameraSegment.get_defaults()

    def update(self):
        origin = (self.player.x, self.player.y)
        for (_, segments_data) in self.LAYER_MAPPINGS.items():
            for (segment_type, (forward, right)) in segments_data:
                move_x, move_y = self.player.direction.get_movement(forward, right)
                map_x = min(max(origin[0] + move_x, 0), len(self.map.data[0]) - 1)
                map_y = min(max(origin[1] + move_y, 0), len(self.map.data) - 1)
                self.segments[segment_type] = TileType(self.map.data[map_y][map_x])

    def draw(self):
        self._draw_skybox()
        for layer in reversed(range(4)):
            for segment_type, _ in self.LAYER_MAPPINGS[layer]:
                if self.segments[segment_type] == TileType.WALL:
                    frame = segment_type.frame
                    sprite = self.SPRITES[segment_type]
                    pyxel.blt(
                        self.rect.x + frame.x, self.rect.y + frame.y,
                        sprite.img, sprite.u, sprite.v,
                        sprite.w, sprite.h,
                        sprite.trans
                    )

    def _draw_skybox(self):
        pyxel.rect(self.rect.x, self.rect.y, self.rect.w, self.SKY_H, 7)
        pyxel.rect(self.rect.x, self.rect.maxy - self.GROUND_H, self.rect.w, self.GROUND_H, 11)