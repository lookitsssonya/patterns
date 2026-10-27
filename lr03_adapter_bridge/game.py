from abc import ABC, abstractmethod


class Game(ABC):
    def __init__(self, renderer):
        self._renderer = renderer

    def set_renderer(self, renderer):
        self._renderer = renderer

    @abstractmethod
    def draw(self): ...
