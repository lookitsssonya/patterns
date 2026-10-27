from abc import ABC, abstractmethod


class IIterator(ABC):
    @abstractmethod
    def has_next(self) -> bool: ...
    @abstractmethod
    def next(self): ...
    @abstractmethod
    def reset(self): ...


class SnakeIterator(IIterator):
    def __init__(self, snake):
        self._snake = snake
        self._i = 0

    def has_next(self):
        return self._i < len(self._snake.body)

    def next(self):
        p = self._snake.body[self._i]
        self._i += 1
        return p

    def reset(self):
        self._i = 0
