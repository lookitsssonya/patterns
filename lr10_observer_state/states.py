from abc import ABC, abstractmethod


class IState(ABC):
    @property
    @abstractmethod
    def name(self) -> str: ...
    @abstractmethod
    def handle_input(self, game, d): ...
    @abstractmethod
    def update(self, game): ...


class RunningState(IState):
    @property
    def name(self): return "Running"

    def handle_input(self, game, d):
        if d:
            game.snake.set_direction(d)

    def update(self, game):
        game.step()


class PausedState(IState):
    @property
    def name(self): return "Paused"

    def handle_input(self, game, d): pass
    def update(self, game): pass


class GameOverState(IState):
    @property
    def name(self): return "GameOver"

    def handle_input(self, game, d): pass
    def update(self, game): pass
