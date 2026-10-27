import random

from .position import Position


class Food:
    def __init__(self, width: int = 20, height: int = 20) -> None:
        self.position = None
        self.type = "Apple"
        self.base_score = 10
        self.field_width = width
        self.field_height = height
        self._decorator = None

    def spawn(self, occupied: list[Position]) -> None:
        free = []
        for x in range(self.field_width):
            for y in range(self.field_height):
                pos = Position(x, y)
                if pos not in occupied:
                    free.append(pos)
        if free:
            self.position = random.choice(free)

    def get_score(self) -> int:
        if self._decorator is not None:
            return self._decorator.get_score()
        return self.base_score

    def set_decorator(self, dec) -> None:
        self._decorator = dec

    def clone(self) -> "Food":
        copy = Food(self.field_width, self.field_height)
        if self.position is not None:
            copy.position = Position(self.position.x, self.position.y)
        copy.type = self.type
        copy.base_score = self.base_score
        copy._decorator = self._decorator
        return copy

    def __repr__(self) -> str:
        return f"{self.type}@{self.position}"
