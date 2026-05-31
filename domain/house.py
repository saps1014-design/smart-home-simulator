class House:
    def __init__(self, name: str):
        self._name = name
        self._rooms = []
        self._users = []
        self._automation_rules = []

    @property
    def name(self) -> str:
        return self._name

    def add_room(self, room):
        self._rooms.append(room)

    def add_user(self, user):
        self._users.append(user)

    def add_automation_rule(self, rule):
        self._automation_rules.append(rule)

    @property
    def rooms(self):
        return list(self._rooms)

    @property
    def users(self):
        return list(self._users)

    @property
    def automation_rules(self):
        return list(self._automation_rules)

    def total_energy_consumption(self) -> float:
        total = 0
        for room in self._rooms:
            for device in room.devices:
                total += device.energy_consumption
        return total

    def get_status(self) -> str:
        status = f"House: {self._name}\n\n"
        for room in self._rooms:
            status += room.get_status()
            status += "\n"
        status += f"Total energy consumption: {self.total_energy_consumption()} kWh"
        return status
    def to_dict(self) -> dict:
        return {
            "name": self._name,
            "rooms": [room.to_dict() for room in self._rooms],
            "users": [user.to_dict() for user in self._users],
            "automation_rules_count": len(self._automation_rules)
        }