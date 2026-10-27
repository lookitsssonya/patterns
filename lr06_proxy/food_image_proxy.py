import os
from abc import ABC, abstractmethod

import pygame


class IFoodImage(ABC):
    @abstractmethod
    def draw(self, screen, x, y):
        ...


def _find_asset(assets_dir: str, name: str) -> str:
    for ext in (".png", ".webp", ".jpg", ".jpeg"):
        path = os.path.join(assets_dir, name + ext)
        if os.path.exists(path):
            return path
    raise FileNotFoundError(
        f"[RealFoodImage] Нет файла {name}.(png|webp|jpg) в {assets_dir}"
    )


class RealFoodImage(IFoodImage):
    def __init__(self, path: str, size: int = 40):
        self._path = path
        self._size = size
        self._surface = self._load()

    def _load(self):
        img = pygame.image.load(self._path).convert_alpha()
        return pygame.transform.scale(
            img,
            (self._size, self._size),
        )

    def draw(self, screen, x, y):
        screen.blit(self._surface, (x, y))


class FoodImageProxy(IFoodImage):
    def __init__(self, path: str, size: int = 40):
        self._path = path
        self._size = size
        self._real: RealFoodImage | None = None

    def draw(self, screen, x, y):
        if self._real is None:
            self._real = RealFoodImage(self._path, self._size)
        self._real.draw(screen, x, y)


def make_food_proxy(
    assets_dir: str,
    name: str,
    size: int = 40,
) -> FoodImageProxy:
    return FoodImageProxy(_find_asset(assets_dir, name), size)
