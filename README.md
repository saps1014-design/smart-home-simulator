SMART HOME SIMULATOR

PROJECT OVERVIEW:

The goal of the project is to simulate how a smart home system works by allowing devices, sensors, users, and automation rules to interact with each other, using object-oriented programming principles.
The simulator includes smart devices such as lights, thermostats, door locks, cameras, and speakers. Sensors generate events that can trigger automation rules, allowing the system to react automatically to situations such as motion detection or smoke detection.

ARCHITECTURE:

The project follows a simple layered architecture:
Presentation Layer
    ↓
Controllers / Automation Engine
    ↓
Domain Objects
    ↓
Persistence Layer

Main folders:

domain/
services/
persistence/
tests/

DESIGN PATTERN USED

Factory Pattern: Used in DeviceFactory to create smart devices.

Observer Pattern: Sensors notify the AutomationEngine when events occur.

Singleton Pattern: The Logger class uses the Singleton pattern to maintain a shared log history.

Command-Style Actions: Automation actions are represented by separate action classes such as turning on devices, sending notifications, and logging events.

SOLID PRINCIPLES

The project applies several SOLID principles:

Single Responsibility Principle
Open/Closed Principle
Liskov Substitution Principle
Dependency Inversion Principle

These principles help keep the system modular and easy to extend.

UML CLASS DIAGRAM

classDiagram

House --> Room 
Room --> SmartDevice

SmartDevice <|-- SmartLight
SmartDevice <|-- SmartThermostat
SmartDevice <|-- SmartDoorLock 
SmartDevice <|-- SecurityCamera 
SmartDevice <|-- SmartSpeaker

SEQUENCE DIAGRAM

Motion Detection Automation

sequenceDiagram

MotionSensor->>AutomationEngine: motion_detected 
AutomationEngine->>AutomationRule: check rule
AutomationRule->>SecurityCamera: turn_on() 
AutomationRule->>NotificationService: send notification

TESTING 

The project includes 9 unit tests covering:

Device state changes
Sensor event handling
Automation rule execution
User permissions
JSON persistence
Energy monitoring

All tests pass successfully using Python's built-in unittest framework.

RUN INSTRUCTIONS

Run the simulator: py main.py
Run the tests: py -m unittest discover

CHALLENGES AND IMPROVEMENTS

One of the main challenges was designing the automation system so that sensors, events, and devices could work together without being tightly coupled. Using the Observer Pattern helped separate event generation from event handling.

If I continue improving this project, I would like to add:
More automation rules
Configurable rules loaded from JSON
Improved persistence with full object reconstruction