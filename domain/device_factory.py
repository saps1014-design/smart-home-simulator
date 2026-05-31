from domain.devices import (
    SmartLight,
    SmartThermostat,
    SmartDoorLock,
    SecurityCamera,
    SmartSpeaker
)


class DeviceFactory:

    @staticmethod
    def create_device(device_type: str, device_id: str, name: str, energy_consumption: float):
        if device_type == "LIGHT":
            return SmartLight(device_id, name, energy_consumption)

        if device_type == "THERMOSTAT":
            return SmartThermostat(device_id, name, energy_consumption)

        if device_type == "DOOR_LOCK":
            return SmartDoorLock(device_id, name, energy_consumption)

        if device_type == "CAMERA":
            return SecurityCamera(device_id, name, energy_consumption)

        if device_type == "SPEAKER":
            return SmartSpeaker(device_id, name, energy_consumption)

        raise ValueError(f"Unknown device type: {device_type}")