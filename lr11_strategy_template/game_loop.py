from abc import ABC, abstractmethod


class GameLoop(ABC):
    def run(self):
        self.on_init()
        while not self.is_over():
            self.on_input()
            self.on_update()
            self.on_render()
        self.on_cleanup()

    @abstractmethod
    def on_init(self): ...
    @abstractmethod
    def on_input(self): ...
    @abstractmethod
    def on_update(self): ...
    @abstractmethod
    def on_render(self): ...
    @abstractmethod
    def on_cleanup(self): ...
    @abstractmethod
    def is_over(self) -> bool: ...
