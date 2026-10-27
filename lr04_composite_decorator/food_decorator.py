from abc import ABC, abstractmethod


class IFoodScore(ABC):
    @abstractmethod
    def get_score(self) -> int: ...
    @abstractmethod
    def get_type(self) -> str: ...


class BaseFood(IFoodScore):
    def __init__(self, base: int, type_: str):
        self._base = base
        self._type = type_

    def get_score(self): return self._base
    def get_type(self): return self._type


class FoodDecorator(IFoodScore):
    def __init__(self, wrapped: IFoodScore):
        self._wrapped = wrapped

    def get_score(self): return self._wrapped.get_score()
    def get_type(self): return self._wrapped.get_type()


class GoldenFood(FoodDecorator):
    def get_score(self): return self._wrapped.get_score() * 3
    def get_type(self): return "Golden" + self._wrapped.get_type()


class DoubleFood(FoodDecorator):
    def get_score(self): return self._wrapped.get_score() * 2
    def get_type(self): return "Double" + self._wrapped.get_type()


class PoisonFood(FoodDecorator):
    def get_score(self): return -self._wrapped.get_score()
    def get_type(self): return "Poison" + self._wrapped.get_type()
