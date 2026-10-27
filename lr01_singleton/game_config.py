import threading


class GameConfig:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    inst = super().__new__(cls)
                    inst.width = 20
                    inst.height = 20
                    inst.speed = 10
                    inst.difficulty = "Normal"
                    cls._instance = inst
        return cls._instance

    def set_difficulty(self, difficulty: str):
        presets = {
            "Easy": {"speed": 5, "width": 15, "height": 15},
            "Normal": {"speed": 10, "width": 20, "height": 20},
            "Hard": {"speed": 20, "width": 25, "height": 25},
        }
        preset = presets.get(difficulty, presets["Normal"])
        self.difficulty = difficulty
        self.speed = preset["speed"]
        self.width = preset["width"]
        self.height = preset["height"]

    def __repr__(self):
        return (
            f"GameConfig({self.width}x{self.height}, "
            f"speed={self.speed}, diff={self.difficulty})"
        )
