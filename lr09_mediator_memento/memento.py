from core.position import Position


class GameMemento:
    def __init__(self, body, score, food_pos, food_type, food_base_score):
        self.body = [Position(p.x, p.y) for p in body]
        self.score = score
        self.food_pos = Position(food_pos.x, food_pos.y) if food_pos else None
        self.food_type = food_type
        self.food_base_score = food_base_score


class GameHistory:
    def __init__(self):
        self._stack = []

    def save(self, m: GameMemento):
        self._stack.append(m)

    def undo(self):
        return self._stack.pop() if self._stack else None

    @property
    def count(self):
        return len(self._stack)
