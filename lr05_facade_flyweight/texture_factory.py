import os
import pygame


class Texture:
    _created = 0

    def __init__(self, kind: str, path: str, size: int = 40):
        self.kind = kind
        self.surface = pygame.image.load(path).convert_alpha()
        self.surface = pygame.transform.scale(self.surface, (size, size))
        Texture._created += 1


def _find_asset(assets_dir: str, name: str) -> str:
    for ext in (".png", ".webp", ".jpg", ".jpeg"):
        p = os.path.join(assets_dir, name + ext)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(
        f"[TextureFactory] Нет файла {name}.(png|webp|jpg) в {assets_dir}"
    )


class TextureFactory:
    def __init__(self, assets_dir: str, size: int = 40):
        self._dir = assets_dir
        self._size = size
        self._cache: dict[str, Texture] = {}

    def get(self, kind: str) -> Texture:
        if kind not in self._cache:
            path = _find_asset(self._dir, kind)
            self._cache[kind] = Texture(kind, path, self._size)
        return self._cache[kind]

    @property
    def created(self):
        return Texture._created

    @property
    def cached(self):
        return len(self._cache)
