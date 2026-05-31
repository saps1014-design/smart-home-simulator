class EnergyService:

    def calculate_total_consumption(self, house) -> float:
        total = 0

        for room in house.rooms:
            for device in room.devices:
                total += device.energy_consumption

        return total

    def get_active_devices(self, house):
        active_devices = []

        for room in house.rooms:
            for device in room.devices:
                if device.energy_consumption > 0:
                    active_devices.append(device)

        return active_devices

    def get_energy_report(self, house) -> str:
        report = "ENERGY REPORT\n"
        report += f"Total consumption: {self.calculate_total_consumption(house)} kWh\n"
        report += "Active devices:\n"

        for device in self.get_active_devices(house):
            report += f"- {device.name}: {device.energy_consumption} kWh\n"

        return report