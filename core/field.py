from .position import Position


class Field:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def is_inside(self, pos: Position) -> bool:
        return 0 <= pos.x < self.width and 0 <= pos.y < self.height
