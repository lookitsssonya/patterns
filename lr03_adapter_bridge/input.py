from abc import ABC, abstractmethod


class IInput(ABC):
    @abstractmethod
    def get_direction(self): ...


class KeyboardInput(IInput):
    def __init__(self):
        self._last = None

    def feed(self, d):
        self._last = d

    def get_direction(self):
        d, self._last = self._last, None
        return d
