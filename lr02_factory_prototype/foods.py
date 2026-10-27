from abc import ABC, abstractmethod


class IFood(ABC):
    @abstractmethod
    def get_score(self) -> int: ...
    @abstractmethod
    def get_type(self) -> str: ...


class Apple(IFood):
    def get_score(self): return 10
    def get_type(self): return "Apple"


class Bonus(IFood):
    def get_score(self): return 25
    def get_type(self): return "Bonus"


class GoldenApple(IFood):
    def get_score(self): return 50
    def get_type(self): return "GoldenApple"
