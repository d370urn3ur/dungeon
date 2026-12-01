import pyxel
from app_protocol import AppProtocol
from model.tile_type import TileType

class ExploreStateMixin:

    def update_explore(self: AppProtocol):
        if pyxel.btnp(pyxel.KEY_LEFT):
            self._turn_player(False)
        elif pyxel.btnp(pyxel.KEY_RIGHT):
            self._turn_player(True)
        elif pyxel.btnp(pyxel.KEY_DOWN):
            self._flip_player()
        elif pyxel.btnp(pyxel.KEY_UP):
            self._move_player()
        self.hud.update()

    def draw_explore(self: AppProtocol):
        self.hud.draw()

    def _move_player(self: AppProtocol):
        (dx,dy) = self.player.direction.get_movement(1, 0)
        next_x, next_y = self.player.x + dx, self.player.y + dy
        if 0 <= next_y < len(self.map.data):
            row = self.map.data[next_y]
            if 0 <= next_x < len(row):
                tile = row[next_x]
                match tile:
                    case TileType.SPACE:
                        self.player.x = next_x
                        self.player.y = next_y

    def _turn_player(self: AppProtocol, right: bool):
        rotation = 1 if right else -1
        new_dir = self.player.direction.turn(rotation)
        self.hud.animate_turn(self.player.direction, new_dir, rotation)
        self.player.direction = new_dir

    def _flip_player(self: AppProtocol):
        new_dir = self.player.direction.turn(2)
        self.hud.animate_turn(self.player.direction, new_dir, 1)
        self.player.direction = new_dir