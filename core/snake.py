from .direction import Direction
from .position import Position


class Snake:
    def __init__(self, start: Position) -> None:
        self.body = [
            start,
            Position(start.x - 1, start.y),
            Position(start.x - 2, start.y),
        ]
        self.direction = Direction.RIGHT
        self._pending = Direction.RIGHT

    def set_direction(self, d: Direction) -> None:
        if d != self._pending.opposite:
            self._pending = d

    def move(self) -> None:
        self.direction = self._pending
        self.body.insert(0, self.body[0] + self.direction.value)
        self.body.pop()

    def grow(self) -> None:
        tail = self.body[-1]
        self.body.append(Position(tail.x, tail.y))

    def shrink(self) -> None:
        if len(self.body) > 1:
            self.body.pop()

    def get_head(self) -> Position:
        return self.body[0]

    def check_self_collision(self) -> bool:
        return self.body[0] in self.body[1:]

    def reset(self, start: Position) -> None:
        self.__init__(start)
