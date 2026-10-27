from abc import ABC, abstractmethod


class IObstacle(ABC):
    @abstractmethod
    def get_type(self) -> str: ...
    @abstractmethod
    def get_color(self) -> tuple: ...


class Wall(IObstacle):
    def get_type(self): return "Wall"
    def get_color(self): return (150, 75, 55)


class Trap(IObstacle):
    def get_type(self): return "Trap"
    def get_color(self): return (200, 55, 50)
