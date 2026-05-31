class Room:
    def __init__(self, name: str):
        self._name = name
        self._devices = []

    @property
    def name(self) -> str:
        return self._name

    def add_device(self, device):
        device.room = self
        self._devices.append(device)

    def remove_device(self, device_id: str):
        self._devices = [
            device for device in self._devices
            if device.device_id != device_id
        ]

    @property
    def devices(self):
        return list(self._devices)

    def get_status(self) -> str:
        status = f"Room: {self._name}\n"
        for device in self._devices:
            status += f"- {device.get_status()}\n"
        return status
    
    def to_dict(self) -> dict:
        return {
            "name": self._name,
            "devices": [device.to_dict() for device in self._devices]
        }