class User:
    def __init__(self, user_id: str, name: str, role: str):
        self._id = user_id
        self._name = name
        self._role = role

    @property
    def user_id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def role(self) -> str:
        return self._role

    def can_manage_devices(self) -> bool:
        return False

    def can_configure_automation(self) -> bool:
        return False

    def can_run_diagnostics(self) -> bool:
        return False

    def __str__(self):
        return f"{self._name} ({self._role})"
    
    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "name": self._name,
            "role": self._role
        }


class Owner(User):
    def __init__(self, user_id: str, name: str):
        super().__init__(user_id, name, "Owner")

    def can_manage_devices(self) -> bool:
        return True

    def can_configure_automation(self) -> bool:
        return True


class Guest(User):
    def __init__(self, user_id: str, name: str):
        super().__init__(user_id, name, "Guest")


class Technician(User):
    def __init__(self, user_id: str, name: str):
        super().__init__(user_id, name, "Technician")

    def can_run_diagnostics(self) -> bool:
        return True