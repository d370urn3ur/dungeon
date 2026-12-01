from typing import Protocol
from model.player import Player
from model.map import Map
from view.hud_view import HUDView

class AppProtocol(Protocol):
    player: Player
    map: Map
    hud: HUDView

    def update_explore(self): ...
    def _move_player(self): ...
    def _turn_player(self, right: bool): ...
    def _flip_player(self): ...