from abc import ABC, abstractmethod
from .foods import Apple, Bonus, GoldenApple
from .obstacles import Wall, Trap


class IGameFactory(ABC):
    @abstractmethod
    def create_food(self): ...
    @abstractmethod
    def create_obstacle(self): ...
    @abstractmethod
    def create_obstacle_count(self) -> int: ...


class EasyLevelFactory(IGameFactory):
    def create_food(self): return Apple()
    def create_obstacle(self): return Wall()
    def create_obstacle_count(self): return 0


class NormalLevelFactory(IGameFactory):
    def create_food(self): return Bonus()
    def create_obstacle(self): return Wall()
    def create_obstacle_count(self): return 5


class HardLevelFactory(IGameFactory):
    def create_food(self): return GoldenApple()
    def create_obstacle(self): return Trap()
    def create_obstacle_count(self): return 12
