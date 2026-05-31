class Notification:
    def __init__(self, message: str, recipient):
        self._message = message
        self._recipient = recipient

    @property
    def message(self) -> str:
        return self._message

    @property
    def recipient(self):
        return self._recipient

    def __str__(self):
        return f"Notification to {self._recipient.name}: {self._message}"


class NotificationService:
    def __init__(self):
        self._notifications = []

    def send(self, message: str, recipient):
        notification = Notification(message, recipient)
        self._notifications.append(notification)
        print(notification)

    @property
    def notifications(self):
        return list(self._notifications)