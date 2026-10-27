class GameFacade:
    def __init__(self, game):
        self._game = game

    def start(self):
        self._game.start()

    def pause(self):
        self._game.pause()

    def resume(self):
        self._game.resume()

    def save(self):
        return self._game.memento_save()

    def load(self, memento):
        self._game.memento_load(memento)

    def status(self) -> dict:
        return {
            "score": self._game.score,
            "len": len(self._game.snake.body),
            "state": self._game.state_name,
        }
