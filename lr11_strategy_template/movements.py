from abc import ABC, abstractmethod
from core.position import Position


class IMovement(ABC):
    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def path(self, head: Position, direction) -> list[Position]:
        ...


class NormalMovement(IMovement):
    @property
    def name(self): return "Normal"

    def path(self, head, d):
        return [head + d.value]


class SpeedMovement(IMovement):
    @property
    def name(self): return "Speed"

    def path(self, head, d):
        dx, dy = d.value
        return [Position(head.x + dx, head.y + dy),
                Position(head.x + dx * 2, head.y + dy * 2)]


class ZigzagMovement(IMovement):
    def __init__(self):
        self._i = 0

    @property
    def name(self): return "Zigzag"

    def path(self, head, d):
        self._i += 1
        first = head + d.value
        if self._i % 2 == 0:
            if d.value[0] != 0:
                second = Position(first.x, first.y + 1)
            else:
                second = Position(first.x + 1, first.y)
            return [first, second]
        return [first]


class InvincibleMovement(IMovement):
    def __init__(self, w, h):
        self._w, self._h = w, h

    @property
    def name(self): return "Invincible"

    def path(self, head, d):
        p = head + d.value
        return [Position(p.x % self._w, p.y % self._h)]
