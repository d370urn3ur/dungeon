import pyxel
from model.direction import Direction
from model.player import Player
from model.tile_type import TileType
from view.controls_view import ControlsView
from view.map_view import MapView
from view.player_view import PlayerView
from view.camera_view import CameraView
from utils import Rect

TEST_MAP = [
    [1,1,1,1,1,1,1,1,1,1,1,1,],
    [1,0,1,0,0,0,0,1,1,1,1,1,],
    [1,0,1,1,0,1,0,1,1,1,1,1,],
    [1,0,0,0,0,1,0,0,0,0,0,1,],
    [1,1,1,1,1,1,1,1,1,1,0,1,],
    [1,0,0,0,0,0,0,0,0,0,0,1,],
    [1,1,1,1,1,1,1,1,1,1,1,1,],
]

class App:

    def __init__(self):
        pyxel.init(128, 128, title='Dungeon', fps=60)
        pyxel.load('res.pyxres')

        self.player = Player(1, 1, Direction.SOUTH)
        self.map = TEST_MAP

        self.camera_view = CameraView(Rect(0,0,64,64), self.player, self.map)
        self.player_view = PlayerView(Rect(64,0,64,64))
        self.map_view = MapView(Rect(64,64,64,64), self.map, self.player)
        self.controls_view = ControlsView(Rect(0,64,64,64))
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btnp(pyxel.KEY_LEFT):
            self._turn_player(False)
        elif pyxel.btnp(pyxel.KEY_RIGHT):
            self._turn_player(True)
        elif pyxel.btnp(pyxel.KEY_DOWN):
            self._flip_player()
        elif pyxel.btnp(pyxel.KEY_UP):
            self._move_player()

        self.map_view.update()
        self.camera_view.update()

    def draw(self):
        pyxel.cls(0)
        self.camera_view.draw()
        self.player_view.draw()
        self.map_view.draw()
        self.controls_view.draw()

    # -- Move to PlayState?
    def _move_player(self):
        (dx,dy) = self.player.direction.get_movement(1, 0)
        next_x, next_y = self.player.x + dx, self.player.y + dy
        if 0 <= next_y < len(self.map):
            row = self.map[next_y]
            if 0 <= next_x < len(row):
                tile = row[next_x]
                match tile:
                    case TileType.SPACE:
                        self.player.x = next_x
                        self.player.y = next_y

    def _turn_player(self, right: bool):
        rotation = 1 if right else -1
        new_dir = self.player.direction.turn(rotation)
        self.map_view.animate_turn(self.player.direction, new_dir, rotation)
        self.player.direction = new_dir

    def _flip_player(self):
        new_dir = self.player.direction.turn(2)
        self.map_view.animate_turn(self.player.direction, new_dir, 1)
        self.player.direction = new_dir
    # --

if __name__ == '__main__':
    App()