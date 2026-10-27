class ApiGateway:
    def __init__(self):
        self._routes = {}
        self._log = []

    def register(self, prefix: str, service):
        self._routes[prefix] = service

    def call(self, path: str, payload=None) -> str:
        self._log.append((path, payload))
        for prefix, svc in self._routes.items():
            if path.startswith(prefix + "/"):
                action = path[len(prefix) + 1:]
                return svc.handle(action, payload)
        return f"404: {path}"

    @property
    def requests(self):
        return len(self._log)
