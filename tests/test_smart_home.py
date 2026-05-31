import os
import unittest

from domain.devices import SmartLight, SecurityCamera, SmartDoorLock
from domain.sensors import MotionSensor, SmokeSensor
from domain.automation import (
    AutomationEngine,
    AutomationRule,
    TurnOnDeviceAction,
    StartRecordingAction,
    UnlockDoorAction
)
from domain.users import Owner, Guest, Technician
from domain.room import Room
from domain.house import House
from services.energy_service import EnergyService
from persistence.json_repository import JsonRepository


class TestObserver:
    def __init__(self):
        self.received_events = []

    def update(self, event):
        self.received_events.append(event)


class TestSmartHomeSimulator(unittest.TestCase):

    def test_device_turns_on(self):
        light = SmartLight("L1", "Test Light", 0.5)

        light.turn_on()

        self.assertEqual(light.energy_consumption, 0.5)

    def test_device_turns_off(self):
        light = SmartLight("L1", "Test Light", 0.5)
        light.turn_on()

        light.turn_off()

        self.assertEqual(light.energy_consumption, 0)

    def test_light_brightness_validation(self):
        light = SmartLight("L1", "Test Light", 0.5)

        light.set_brightness(80)

        self.assertIn("Brightness: 80%", light.get_status())

    def test_motion_sensor_notifies_observer(self):
        sensor = MotionSensor("MS1", "Motion Sensor", "Hallway")
        observer = TestObserver()
        sensor.attach(observer)

        sensor.detect_motion()

        self.assertEqual(len(observer.received_events), 1)
        self.assertEqual(observer.received_events[0].event_type, "motion_detected")

    def test_motion_rule_turns_on_camera(self):
        camera = SecurityCamera("C1", "Test Camera", 2.0)
        sensor = MotionSensor("MS1", "Motion Sensor", "Hallway")
        engine = AutomationEngine()

        rule = AutomationRule("Turn camera on", "motion_detected")
        rule.add_action(TurnOnDeviceAction(camera))
        rule.add_action(StartRecordingAction(camera))

        engine.add_rule(rule)
        sensor.attach(engine)

        sensor.detect_motion()

        self.assertIn("ON", camera.get_status())
        self.assertIn("RECORDING", camera.get_status())

    def test_smoke_rule_unlocks_door(self):
        door_lock = SmartDoorLock("D1", "Front Door", 0.3)
        sensor = SmokeSensor("SS1", "Smoke Sensor", "Kitchen")
        engine = AutomationEngine()

        rule = AutomationRule("Unlock door on smoke", "smoke_detected")
        rule.add_action(UnlockDoorAction(door_lock, "Automation System"))

        engine.add_rule(rule)
        sensor.attach(engine)

        sensor.detect_smoke()

        self.assertIn("UNLOCKED", door_lock.get_status())

    def test_owner_permissions(self):
        owner = Owner("U1", "Sergio")

        self.assertTrue(owner.can_manage_devices())
        self.assertTrue(owner.can_configure_automation())

    def test_guest_permissions(self):
        guest = Guest("U2", "Guest User")

        self.assertFalse(guest.can_manage_devices())
        self.assertFalse(guest.can_configure_automation())

    def test_persistence_save_and_load(self):
        file_path = "test_smart_home_data.json"

        house = House("Test House")
        room = Room("Test Room")
        light = SmartLight("L1", "Test Light", 0.5)
        owner = Owner("U1", "Sergio")

        room.add_device(light)
        house.add_room(room)
        house.add_user(owner)

        repository = JsonRepository(file_path)
        repository.save(house)

        loaded_data = repository.load()

        self.assertEqual(loaded_data["name"], "Test House")
        self.assertEqual(len(loaded_data["rooms"]), 1)
        self.assertEqual(len(loaded_data["users"]), 1)

        if os.path.exists(file_path):
            os.remove(file_path)


if __name__ == "__main__":
    unittest.main()