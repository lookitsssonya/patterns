from abc import ABC, abstractmethod
import os
from .score import Score


class IScoreRepository(ABC):
    @abstractmethod
    def add(self, score): ...
    @abstractmethod
    def all(self): ...
    @abstractmethod
    def top(self, n=5): ...


class InMemoryScoreRepository(IScoreRepository):
    def __init__(self):
        self._items = []
        self._next = 1

    def add(self, score):
        score.id = self._next
        self._next += 1
        self._items.append(score)

    def all(self):
        return list(self._items)

    def top(self, n=5):
        return sorted(self._items, key=lambda s: s.points, reverse=True)[:n]


class FileScoreRepository(IScoreRepository):
    def __init__(self, path: str):
        self._path = path
        self._mem = InMemoryScoreRepository()
        self._load()

    def _load(self):
        if not os.path.exists(self._path):
            return
        with open(self._path, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 3:
                    s = Score(parts[1], int(parts[2]))
                    s.id = int(parts[0])
                    self._mem.add(s)

    def _flush(self):
        with open(self._path, "w", encoding="utf-8") as f:
            for s in self._mem.all():
                f.write(f"{s.id}|{s.player}|{s.points}\n")

    def add(self, score):
        self._mem.add(score)
        self._flush()

    def all(self):
        return self._mem.all()

    def top(self, n=5):
        return self._mem.top(n)
