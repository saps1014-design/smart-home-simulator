class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance._logs = []
        return cls._instance

    def log(self, message: str):
        self._logs.append(message)
        print(f"LOG: {message}")

    @property
    def logs(self):
        return list(self._logs)