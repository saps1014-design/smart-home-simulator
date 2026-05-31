from abc import ABC, abstractmethod
from .events import (
    MotionDetectedEvent,
    TemperatureChangedEvent,
    SmokeDetectedEvent,
    DoorOpenedEvent,
    DoorClosedEvent
)


class Sensor(ABC):
    def __init__(self, sensor_id: str, name: str, room_name: str):
        self._id = sensor_id
        self._name = name
        self._room_name = room_name
        self._observers = []

    @property
    def sensor_id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def room_name(self) -> str:
        return self._room_name

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self, event):
        for observer in self._observers:
            observer.update(event)

    @abstractmethod
    def get_status(self) -> str:
        pass


class MotionSensor(Sensor):
    def __init__(self, sensor_id: str, name: str, room_name: str):
        super().__init__(sensor_id, name, room_name)
        self._motion_detected = False

    def detect_motion(self):
        self._motion_detected = True
        event = MotionDetectedEvent(self._room_name)
        self.notify(event)

    def clear_motion(self):
        self._motion_detected = False

    def get_status(self) -> str:
        status = "MOTION DETECTED" if self._motion_detected else "NO MOTION"
        return f"{self._name}: {status}"


class TemperatureSensor(Sensor):
    def __init__(self, sensor_id: str, name: str, room_name: str, initial_temperature: float):
        super().__init__(sensor_id, name, room_name)
        self._current_temperature = initial_temperature

    def change_temperature(self, temperature: float):
        self._current_temperature = temperature
        event = TemperatureChangedEvent(self._room_name, temperature)
        self.notify(event)

    def get_status(self) -> str:
        return f"{self._name}: {self._current_temperature}°C"


class SmokeSensor(Sensor):
    def __init__(self, sensor_id: str, name: str, room_name: str):
        super().__init__(sensor_id, name, room_name)
        self._smoke_detected = False

    def detect_smoke(self):
        self._smoke_detected = True
        event = SmokeDetectedEvent(self._room_name)
        self.notify(event)

    def clear_smoke(self):
        self._smoke_detected = False

    def get_status(self) -> str:
        status = "SMOKE DETECTED" if self._smoke_detected else "NO SMOKE"
        return f"{self._name}: {status}"


class DoorSensor(Sensor):
    def __init__(self, sensor_id: str, name: str, room_name: str):
        super().__init__(sensor_id, name, room_name)
        self._door_open = False

    def open_door(self):
        self._door_open = True
        event = DoorOpenedEvent(self._room_name)
        self.notify(event)

    def close_door(self):
        self._door_open = False
        event = DoorClosedEvent(self._room_name)
        self.notify(event)

    def get_status(self) -> str:
        status = "OPEN" if self._door_open else "CLOSED"
        return f"{self._name}: Door is {status}"