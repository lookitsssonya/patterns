class CommandInvoker:
    def __init__(self):
        self._history = []

    def execute(self, cmd):
        cmd.execute()
        self._history.append(cmd)

    def register(self, cmd):
        self._history.append(cmd)

    def undo(self):
        if self._history:
            return self._history.pop().undo()

    @property
    def size(self):
        return len(self._history)
