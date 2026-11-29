from datetime import datetime



class Vehicle:

    def __init__(self, vehicle_id, battery, temperature, location, status):
        self.vehicle_id = vehicle_id
        self.battery = battery
        self.temperature = temperature
        self.location = location
        self.status = status
        self.last_timestamp = None

    def get_battery(self):
        return self.battery

    def get_temperature(self):
        return self.temperature

    def update_battery(self, battery):
        self.battery = battery

    def update_temperature(self, temperature):
        self.temperature = temperature

    def update_location(self, location):
        self.location = location

    def update_telemetry(self, battery, temperature, location, timestamp):
        converted_timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")

        if self.last_timestamp is None or converted_timestamp > self.last_timestamp:
            self.last_timestamp = converted_timestamp
            self.battery = battery
            self.temperature = temperature
            self.location = location
            return True
        return False



class FleetManager:

    def __init__(self, vehicles):
        self.vehicles = vehicles

    def get_vehicle(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                return vehicle

        return None

    def get_low_battery_vehicles(self, threshold):
        low_battery = []
        for vehicle in self.vehicles:
            if vehicle.battery < threshold:
                low_battery.append(vehicle.vehicle_id)

        return low_battery

    def get_vehicle_temperatures(self):
        temperatures = []
        for vehicle in self.vehicles:
            temperatures.append(vehicle.temperature)

        return temperatures

    def update_vehicle(self, vehicle_id, battery, temperature, location):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                vehicle.battery = battery
                vehicle.temperature = temperature
                vehicle.location = location

        return True

    def get_vehicles_by_status(self, status):
        results = []
        for vehicle in self.vehicles:
            if vehicle.status == status:
                results.append(vehicle.vehicle_id)

        return results

    def get_average_battery(self):
        total = 0
        for vehicle in self.vehicles:
            total += vehicle.battery

        return total / len(self.vehicles)

    def get_vehicles_requiring_maintenance(self):
        maintenance = []
        for vehicle in self.vehicles:
            if vehicle.battery < 20 or vehicle.temperature > 85:
                maintenance.append(vehicle.vehicle_id)
                vehicle.status = "MAINTENANCE"
        return maintenance


vehicles = [
    Vehicle("V001", 85, 45, "North", "ACTIVE"),
    Vehicle("V002", 20, 80, "South", "ACTIVE"),
    Vehicle("V003", 55, 60, "East", "IDLE"),
    Vehicle("V004", 10, 95, "West", "ERROR"),
    Vehicle("V005", 90, 40, "North", "ACTIVE")
]


fleet = FleetManager(vehicles)


print("Low battery vehicles:")
print(fleet.get_low_battery_vehicles(30))


print("Average battery:")
print(fleet.get_average_battery())


print("Vehicles with errors:")
print(fleet.get_vehicles_by_status("ERROR"))


fleet.update_vehicle("V002", 75, 50, "North")


print("Updated vehicle:")
print(fleet.get_vehicle("V002").battery)