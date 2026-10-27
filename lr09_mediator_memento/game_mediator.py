class GameMediator:
    def __init__(self):
        self.snake = None
        self.food = None
        self.score = 0
        self.observers = []

    def attach(self, o):
        self.observers.append(o)

    def notify(self):
        for o in self.observers:
            o.update(self.score)
