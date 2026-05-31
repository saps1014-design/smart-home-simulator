from abc import ABC, abstractmethod


class SmartDevice(ABC):
    def __init__(self, device_id: str, name: str, energy_consumption: float):
        self._id = device_id
        self._name = name
        self._power_state = False
        self._room = None
        self._energy_consumption = energy_consumption

    @property
    def device_id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def room(self):
        return self._room

    @room.setter
    def room(self, room):
        self._room = room

    @property
    def energy_consumption(self) -> float:
        if self._power_state:
            return self._energy_consumption
        return 0

    def turn_on(self):
        self._power_state = True

    def turn_off(self):
        self._power_state = False

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "name": self._name,
            "type": self.__class__.__name__,
            "power_state": self._power_state,
            "room": self._room.name if self._room else None,
            "energy_consumption": self._energy_consumption
        }

    @abstractmethod
    def get_status(self) -> str:
        pass


class SmartLight(SmartDevice):
    def __init__(self, device_id: str, name: str, energy_consumption: float):
        super().__init__(device_id, name, energy_consumption)
        self._brightness = 50
        self._color_mode = "white"

    def set_brightness(self, brightness: int):
        if brightness < 0 or brightness > 100:
            raise ValueError("Brightness must be between 0 and 100")
        self._brightness = brightness

    def set_color_mode(self, color_mode: str):
        self._color_mode = color_mode

    def get_status(self) -> str:
        state = "ON" if self._power_state else "OFF"
        return f"{self._name} - {state} - Brightness: {self._brightness}% - Color: {self._color_mode}"


class SmartThermostat(SmartDevice):
    def __init__(self, device_id: str, name: str, energy_consumption: float):
        super().__init__(device_id, name, energy_consumption)
        self._target_temperature = 22
        self._current_temperature = 20
        self._eco_mode = False

    def set_target_temperature(self, temperature: float):
        self._target_temperature = temperature

    def set_current_temperature(self, temperature: float):
        self._current_temperature = temperature

    def enable_eco_mode(self):
        self._eco_mode = True

    def disable_eco_mode(self):
        self._eco_mode = False

    def get_status(self) -> str:
        state = "ON" if self._power_state else "OFF"
        eco = "ON" if self._eco_mode else "OFF"
        return f"{self._name} - {state} - Target: {self._target_temperature}°C - Current: {self._current_temperature}°C - Eco: {eco}"


class SmartDoorLock(SmartDevice):
    def __init__(self, device_id: str, name: str, energy_consumption: float):
        super().__init__(device_id, name, energy_consumption)
        self._locked = True
        self._access_history = []

    def lock(self, user_name: str):
        self._locked = True
        self._access_history.append(f"{user_name} locked the door")

    def unlock(self, user_name: str):
        self._locked = False
        self._access_history.append(f"{user_name} unlocked the door")

    def get_access_history(self):
        return list(self._access_history)

    def get_status(self) -> str:
        state = "ON" if self._power_state else "OFF"
        lock_state = "LOCKED" if self._locked else "UNLOCKED"
        return f"{self._name} - {state} - Door is {lock_state}"


class SecurityCamera(SmartDevice):
    def __init__(self, device_id: str, name: str, energy_consumption: float):
        super().__init__(device_id, name, energy_consumption)
        self._motion_detected = False
        self._recording = False

    def detect_motion(self):
        self._motion_detected = True

    def clear_motion(self):
        self._motion_detected = False

    def start_recording(self):
        self._recording = True

    def stop_recording(self):
        self._recording = False

    def get_status(self) -> str:
        state = "ON" if self._power_state else "OFF"
        recording = "RECORDING" if self._recording else "NOT RECORDING"
        motion = "MOTION DETECTED" if self._motion_detected else "NO MOTION"
        return f"{self._name} - {state} - {recording} - {motion}"


class SmartSpeaker(SmartDevice):
    def __init__(self, device_id: str, name: str, energy_consumption: float):
        super().__init__(device_id, name, energy_consumption)
        self._volume = 30
        self._playing = False

    def set_volume(self, volume: int):
        if volume < 0 or volume > 100:
            raise ValueError("Volume must be between 0 and 100")
        self._volume = volume

    def play_music(self):
        self._playing = True

    def stop_music(self):
        self._playing = False

    def execute_voice_command(self, command: str):
        return f"Executing voice command: {command}"

    def get_status(self) -> str:
        state = "ON" if self._power_state else "OFF"
        playing = "PLAYING" if self._playing else "STOPPED"
        return f"{self._name} - {state} - Volume: {self._volume} - {playing}"