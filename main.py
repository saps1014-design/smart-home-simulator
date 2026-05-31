from domain.devices import SmartLight, SmartThermostat, SmartDoorLock, SecurityCamera, SmartSpeaker
from domain.room import Room
from domain.house import House
from domain.automation import (
    AutomationEngine,
    AutomationRule,
    TurnOnDeviceAction,
    StartRecordingAction,
    UnlockDoorAction,
    SendNotificationAction,
    LogAction
)
from domain.users import Owner, Guest, Technician
from domain.notification_service import NotificationService
from domain.automation import SendNotificationAction, LogAction
from domain.device_factory import DeviceFactory
from services.energy_service import EnergyService
from persistence.json_repository import JsonRepository


house = House("Sergio Smart Home")

owner = Owner("U1", "Sergio")
guest = Guest("U2", "Guest User")
technician = Technician("U3", "Technician User")

house.add_user(owner)
house.add_user(guest)
house.add_user(technician)

notification_service = NotificationService()

living_room = Room("Living Room")
hallway = Room("Hallway")

light = DeviceFactory.create_device("LIGHT", "L1", "Living Room Light", 0.8)
thermostat = DeviceFactory.create_device("THERMOSTAT", "T1", "Main Thermostat", 1.5)
door_lock = DeviceFactory.create_device("DOOR_LOCK", "D1", "Front Door Lock", 0.3)
camera = DeviceFactory.create_device("CAMERA", "C1", "Hallway Camera", 2.0)
speaker = DeviceFactory.create_device("SPEAKER", "S1", "Living Room Speaker", 1.2)

living_room.add_device(light)
living_room.add_device(thermostat)
living_room.add_device(speaker)

hallway.add_device(door_lock)
hallway.add_device(camera)

house.add_room(living_room)
house.add_room(hallway)

light.turn_on()
light.set_brightness(80)
light.set_color_mode("warm white")

thermostat.turn_on()
thermostat.set_target_temperature(23)

camera.turn_on()
camera.start_recording()

speaker.turn_on()
speaker.play_music()

print(house.get_status())

energy_service = EnergyService()
print("\n" + energy_service.get_energy_report(house))

repository = JsonRepository("smart_home_data.json")
repository.save(house)

loaded_data = repository.load()

print("\nPERSISTENCE TEST")
print("Saved and loaded house name:", loaded_data["name"])
print("Rooms saved:", len(loaded_data["rooms"]))
print("Users saved:", len(loaded_data["users"]))

from domain.sensors import MotionSensor, TemperatureSensor, SmokeSensor, DoorSensor


automation_engine = AutomationEngine()

motion_rule = AutomationRule(
    "Turn on hallway camera when motion is detected",
    "motion_detected"
)
motion_rule.add_action(TurnOnDeviceAction(camera))
motion_rule.add_action(StartRecordingAction(camera))
motion_rule.add_action(
    SendNotificationAction(
        notification_service,
        "Motion detected in the hallway. Camera started recording.",
        owner
    )
)
motion_rule.add_action(
    LogAction("Motion automation rule executed.")
)

smoke_rule = AutomationRule(
    "Unlock front door when smoke is detected",
    "smoke_detected"
)
smoke_rule.add_action(UnlockDoorAction(door_lock, "Automation System"))

automation_engine.add_rule(motion_rule)
automation_engine.add_rule(smoke_rule)
smoke_rule.add_action(
    SendNotificationAction(
        notification_service,
        "Smoke detected in the kitchen. Front door unlocked.",
        owner
    )
)
smoke_rule.add_action(
    LogAction("Smoke automation rule executed.")
)

motion_sensor = MotionSensor("MS1", "Hallway Motion Sensor", "Hallway")
temperature_sensor = TemperatureSensor("TS1", "Living Room Temperature Sensor", "Living Room", 20)
smoke_sensor = SmokeSensor("SS1", "Kitchen Smoke Sensor", "Kitchen")
door_sensor = DoorSensor("DS1", "Front Door Sensor", "Hallway")

motion_sensor.attach(automation_engine)
temperature_sensor.attach(automation_engine)
smoke_sensor.attach(automation_engine)
door_sensor.attach(automation_engine)

print("\nSENSOR EVENTS")
motion_sensor.detect_motion()
temperature_sensor.change_temperature(25)
door_sensor.open_door()
smoke_sensor.detect_smoke()