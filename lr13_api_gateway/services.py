from abc import ABC, abstractmethod


class IService(ABC):
    @abstractmethod
    def handle(self, action: str, payload=None) -> str:
        ...


class GameService(IService):
    def __init__(self):
        self.state = "idle"

    def handle(self, action, payload=None):
        if action == "start":
            self.state = "running"
            return "Game started"
        if action == "pause":
            self.state = "paused"
            return "Game paused"
        if action == "resume":
            self.state = "running"
            return "Game resumed"
        return f"Unknown: {action}"


class ScoreService(IService):
    def __init__(self):
        self.total = 0

    def handle(self, action, payload=None):
        if action == "add":
            try:
                self.total += int(payload)
                return f"+{payload} (total={self.total})"
            except (TypeError, ValueError):
                return "Bad score"
        return "Unknown"


class LeaderboardService(IService):
    def __init__(self):
        self.top = []

    def handle(self, action, payload=None):
        if action == "submit":
            self.top.append(int(payload))
            self.top = sorted(self.top, reverse=True)[:5]
            return f"Top={self.top}"
        return "Unknown"
