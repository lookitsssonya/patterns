from core.food import Food


class FoodPrototypeRegistry:
    def __init__(self):
        self._prototypes = {}

    def register(self, key: str, food: Food):
        self._prototypes[key] = food

    def clone(self, key: str, width: int = 20, height: int = 20) -> Food:
        proto = self._prototypes.get(key)
        if proto is None:
            f = Food(width, height)
            f.type = "Apple"
            f.base_score = 10
            return f
        c = proto.clone()
        c.field_width = width
        c.field_height = height
        return c
