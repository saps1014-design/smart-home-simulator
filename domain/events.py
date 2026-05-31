from datetime import datetime


class Event:
    def __init__(self, event_type: str, room_name: str, message: str):
        self._event_type = event_type
        self._room_name = room_name
        self._message = message
        self._timestamp = datetime.now()

    @property
    def event_type(self) -> str:
        return self._event_type

    @property
    def room_name(self) -> str:
        return self._room_name

    @property
    def message(self) -> str:
        return self._message

    @property
    def timestamp(self):
        return self._timestamp

    def __str__(self) -> str:
        return f"[{self._timestamp}] {self._event_type} in {self._room_name}: {self._message}"


class MotionDetectedEvent(Event):
    def __init__(self, room_name: str):
        super().__init__(
            "motion_detected",
            room_name,
            "Motion was detected"
        )


class TemperatureChangedEvent(Event):
    def __init__(self, room_name: str, temperature: float):
        super().__init__(
            "temperature_changed",
            room_name,
            f"Temperature changed to {temperature}°C"
        )
        self._temperature = temperature

    @property
    def temperature(self) -> float:
        return self._temperature


class SmokeDetectedEvent(Event):
    def __init__(self, room_name: str):
        super().__init__(
            "smoke_detected",
            room_name,
            "Smoke was detected"
        )


class DoorOpenedEvent(Event):
    def __init__(self, room_name: str):
        super().__init__(
            "door_opened",
            room_name,
            "Door was opened"
        )


class DoorClosedEvent(Event):
    def __init__(self, room_name: str):
        super().__init__(
            "door_closed",
            room_name,
            "Door was closed"
        )