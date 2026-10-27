from core.direction import Direction


class Controller:
    def __init__(self, model):
        self.model = model

    def key(self, code: str):
        mp = {"up": Direction.UP, "down": Direction.DOWN,
              "left": Direction.LEFT, "right": Direction.RIGHT}
        if code in mp:
            self.model.snake.set_direction(mp[code])

    def step(self):
        self.model.update()
