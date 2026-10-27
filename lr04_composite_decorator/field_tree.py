from abc import ABC, abstractmethod


class IGameElement(ABC):
    @abstractmethod
    def positions(self) -> set: ...


class CellElement(IGameElement):
    def __init__(self, position, color):
        self.position = position
        self.color = color

    def positions(self):
        return {self.position}


class FieldTree(IGameElement):
    def __init__(self):
        self._children = []

    def add(self, el):
        self._children.append(el)

    def remove(self, el):
        self._children.remove(el)

    def clear(self):
        self._children.clear()

    def positions(self):
        out = set()
        for c in self._children:
            out |= c.positions()
        return out

    def render_info(self):
        for c in self._children:
            yield c.position, c.color
