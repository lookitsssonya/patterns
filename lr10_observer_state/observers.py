from abc import ABC, abstractmethod


class IObserver(ABC):
    @abstractmethod
    def update(self, score: int): ...


class ScoreDisplay(IObserver):
    def __init__(self):
        self.value = 0

    def update(self, score):
        self.value = score


class HighScoreTracker(IObserver):
    def __init__(self):
        self.best = 0

    def update(self, score):
        if score > self.best:
            self.best = score
