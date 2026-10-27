from core.direction import Direction
from .input import IInput


class MouseSensor:
    def __init__(self):
        self.dx = 0
        self.dy = 0

    def update(self, dx, dy):
        self.dx, self.dy = dx, dy

    def reset(self):
        self.dx = 0
        self.dy = 0


class MouseAdapter(IInput):
    def __init__(self, sensor: MouseSensor, threshold: int = 3):
        self._sensor = sensor
        self._threshold = threshold

    def get_direction(self):
        dx, dy = self._sensor.dx, self._sensor.dy
        self._sensor.reset()
        if abs(dx) < self._threshold and abs(dy) < self._threshold:
            return None
        if abs(dx) > abs(dy):
            return Direction.RIGHT if dx > 0 else Direction.LEFT
        return Direction.DOWN if dy > 0 else Direction.UP
