from services.logger import Logger

class AutomationAction:
    def execute(self):
        raise NotImplementedError()


class TurnOnDeviceAction(AutomationAction):
    def __init__(self, device):
        self._device = device

    def execute(self):
        self._device.turn_on()
        print(f"ACTION: {self._device.name} turned on")


class TurnOffDeviceAction(AutomationAction):
    def __init__(self, device):
        self._device = device

    def execute(self):
        self._device.turn_off()
        print(f"ACTION: {self._device.name} turned off")


class StartRecordingAction(AutomationAction):
    def __init__(self, camera):
        self._camera = camera

    def execute(self):
        self._camera.start_recording()
        print(f"ACTION: {self._camera.name} started recording")


class UnlockDoorAction(AutomationAction):
    def __init__(self, door_lock, user_name: str):
        self._door_lock = door_lock
        self._user_name = user_name

    def execute(self):
        self._door_lock.unlock(self._user_name)
        print(f"ACTION: {self._door_lock.name} unlocked")


class AutomationRule:
    def __init__(self, name: str, event_type: str):
        self._name = name
        self._event_type = event_type
        self._actions = []
        self._active = True

    @property
    def name(self) -> str:
        return self._name

    @property
    def active(self) -> bool:
        return self._active

    def add_action(self, action: AutomationAction):
        self._actions.append(action)

    def activate(self):
        self._active = True

    def deactivate(self):
        self._active = False

    def matches(self, event) -> bool:
        return self._active and event.event_type == self._event_type

    def execute(self):
        print(f"RULE TRIGGERED: {self._name}")
        for action in self._actions:
            action.execute()


class AutomationEngine:
    def __init__(self):
        self._rules = []

    def add_rule(self, rule: AutomationRule):
        self._rules.append(rule)

    @property
    def rules(self):
        return list(self._rules)

    def update(self, event):
        print(f"AUTOMATION ENGINE RECEIVED: {event}")
        for rule in self._rules:
            if rule.matches(event):
                rule.execute()

class SendNotificationAction(AutomationAction):
    def __init__(self, notification_service, message: str, recipient):
        self._notification_service = notification_service
        self._message = message
        self._recipient = recipient

    def execute(self):
        self._notification_service.send(self._message, self._recipient)


class LogAction(AutomationAction):
    def __init__(self, message: str):
        self._message = message
        self._logger = Logger()

    def execute(self):
        self._logger.log(self._message)