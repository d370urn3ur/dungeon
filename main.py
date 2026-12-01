import pyxel
from model.direction import Direction
from model.player import Player
from model.map import Map, TEST_MAP, TEST_INTERACTIONS
from view.hud_view import HUDView
from state.game_state import GameState
from state.state_explore import ExploreStateMixin
from app_protocol import AppProtocol

class App(ExploreStateMixin, AppProtocol):

    def __init__(self):
        pyxel.init(128, 128, title='Dungeon', fps=60)
        pyxel.load('res.pyxres')

        self.state = GameState.EXPLORE

        self.player = Player(1, 1, Direction.SOUTH)
        self.map = Map(TEST_MAP, TEST_INTERACTIONS)

        self.hud = HUDView(self.player, self.map)

        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        match self.state:
            case GameState.EXPLORE:
                self.update_explore()

    def draw(self):
        pyxel.cls(0)
        match self.state:
            case GameState.EXPLORE:
                self.draw_explore()

    def change_state(self, new_state: GameState):
        old_state = self.state
        self.state = new_state
        match new_state:
            case GameState.EXPLORE:
                # TODO: cleanup each state based on transition
                print('Returned to dungeon')

if __name__ == '__main__':
    App()