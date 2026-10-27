from datetime import datetime


class Score:
    def __init__(self, player: str, points: int):
        self.id = 0
        self.player = player
        self.points = points
        self.date = datetime.now()

    def __repr__(self):
        return f"[{self.id}] {self.player}={self.points}"
