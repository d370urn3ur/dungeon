from model.direction import Direction
from model.player import Player
from utils import Rect
import pyxel

class CompassAnim:

    ANIM_DUR = 1 / (0.4 * 60)

    def __init__(self, start: Direction, end: Direction, rotation: int):
        self.start = start
        self.end = end
        self.rotation = rotation
        self.progress = 0

    def update(self):
        if self.progress < 1:
            self.progress += self.ANIM_DUR

    @property
    def finished(self) -> bool:
        return self.progress >= 1

class Compass:

    def __init__(self, rect: Rect, player: Player):
        self.rect = rect
        self.player = player
        self.animator = None

    def update(self):
        if self.animator:
            self.animator.update()
            if self.animator.finished:
                self.animator = None

    def draw(self):
        if self.animator:
            self._draw_animation(self.animator)
        else:
            self._draw_text(self.rect.x, self.rect.y, self.player.direction, 0)

    def animate_turn(self, curr_dir: Direction, new_dir: Direction, rotation: int):
        if curr_dir != new_dir:
            self.animator = CompassAnim(curr_dir, new_dir, rotation)

    def _draw_animation(self, animator: CompassAnim):
        pyxel.clip(self.rect.x, self.rect.y, self.rect.w, self.rect.h)
        offset = int(animator.rotation * (self.rect.w * animator.progress))
        self._draw_text(
            self.rect.x - offset,
            self.rect.y,
            animator.start,
            -animator.rotation
        )
        self._draw_text(
            self.rect.x + (self.rect.w * animator.rotation) - offset,
            self.rect.y,
            animator.end,
            0
        )
        pyxel.clip()

    def _draw_text(self, x: int, y: int, direction: Direction, rotation: int):
        ins_y = y + 2
        if rotation <= 0:
            pyxel.text(x + 1, ins_y, direction.compass_markers[0], 3)
        pyxel.text(x + (self.rect.w // 2), ins_y, direction.compass_markers[1], 11)
        if rotation >= 0:
            pyxel.text(x + (self.rect.w - 8), ins_y, direction.compass_markers[2], 3)