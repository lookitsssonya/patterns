from abc import ABC, abstractmethod
from core.position import Position


class ICommand(ABC):
    @abstractmethod
    def execute(self): ...
    @abstractmethod
    def undo(self): ...


class MoveCommand(ICommand):
    def __init__(self, snake, direction, strategy):
        self._snake = snake
        self._direction = direction
        self._strategy = strategy
        self._old_body = None
        self._old_dir = None

    def execute(self):
        self._old_dir = self._snake.direction
        self._old_body = [Position(p.x, p.y) for p in self._snake.body]

        self._snake.set_direction(self._direction)
        self._snake.direction = self._snake._pending

        path = self._strategy.path(self._snake.body[0], self._snake.direction)
        for p in path:
            self._snake.body.insert(0, p)
            self._snake.body.pop()

    def undo(self):
        self._snake.direction = self._old_dir
        self._snake._pending = self._old_dir
        self._snake.body = self._old_body


class EatCommand(ICommand):
    def __init__(self, game):
        self._game = game
        self._old_score = 0
        self._old_food_pos = None
        self._old_food_type = None
        self._old_food_base = None

    def execute(self):
        self._old_score = self._game.score
        self._old_food_pos = self._game.food.position
        self._old_food_type = self._game.food.type
        self._old_food_base = self._game.food.base_score
        self._game.score += self._game.food.get_score()
        self._game.snake.grow()
        self._game.food.spawn(self._game.snake.body)

    def undo(self):
        self._game.score = self._old_score
        self._game.snake.shrink()
        self._game.food.position = self._old_food_pos
        self._game.food.type = self._old_food_type
        self._game.food.base_score = self._old_food_base


class TickCommand(ICommand):
    def __init__(self):
        self._parts = []

    def add(self, cmd: ICommand):
        self._parts.append(cmd)

    def execute(self):
        for c in self._parts:
            c.execute()

    def undo(self):
        for c in reversed(self._parts):
            c.undo()
