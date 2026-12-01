from model.player import Player
from model.direction import Direction
from model.map import Map
from view.camera_view import CameraView
from view.player_view import PlayerView
from view.map_view import MapView
from view.controls_view import ControlsView
from utils import Rect

class HUDView:

    def __init__(self, player: Player, map: Map):
        self.camera_view = CameraView(Rect(0,0,64,64), player, map)
        self.player_view = PlayerView(Rect(64,0,64,64))
        self.map_view = MapView(Rect(64,64,64,64), map, player)
        self.controls_view = ControlsView(Rect(0,64,64,64))

    def update(self):
        self.map_view.update()
        self.camera_view.update()

    def draw(self):
        self.camera_view.draw()
        self.player_view.draw()
        self.map_view.draw()
        self.controls_view.draw()

    def animate_turn(self, old_dir: Direction, new_dir: Direction, rotation: int):
        self.map_view.animate_turn(old_dir, new_dir, rotation)
