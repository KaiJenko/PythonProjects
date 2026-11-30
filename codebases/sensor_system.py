class Sensor:
    def __init__(self, sensor_id, sensor_type, vehicle_id):
        self.sensor_id = sensor_id
        self.sensor_type = sensor_type
        self.vehicle_id = vehicle_id
        self.readings = []

    def add_reading(self, value, timestamp):
        add = False
        if self.sensor_type == "BATTERY":
            if isinstance(value, (int, float)) and 0 <= value <= 100:
                add = True
        elif self.sensor_type == "TEMPERATURE":
            if isinstance(value, (int, float)) and -50 <= value <= 150:
                add = True
        elif self.sensor_type == "GPS":
            if isinstance(value, tuple) and len(value) == 2:
                lat, long = value
                if isinstance(lat, (int, float)) and isinstance(long, (int, float)):
                    if -90 <= lat <= 90 and -180 <= long <= 180:
                        add = True

        if add:
            self.readings.append({
                "value": value,
                "timestamp": timestamp
            })

        else:
            raise ValueError("Invalid input for sensor")

    def get_latest_reading(self):
        return self.readings[-1]


class MonitoringSystem:
    def __init__(self, sensors):
        self.sensors = sensors

    def get_sensor(self, sensor_id):
        for sensor in self.sensors:
            if sensor.sensor_id == sensor_id:
                return sensor

    def get_vehicle_readings(self, vehicle_id):
        results = []

        for sensor in self.sensors:
            if sensor.vehicle_id == vehicle_id:
                results.append(sensor.get_latest_reading())

        return results

    def get_high_temperature_sensors(self, threshold):
        results = []

        for sensor in self.sensors:
            reading = sensor.get_latest_reading()

            if reading["value"] > threshold:
                results.append(sensor.sensor_id)

        return results

    def update_sensor(self, sensor_id, value, timestamp):
        for sensor in self.sensors:
            if sensor.sensor_id == sensor_id:
                sensor.add_reading(value, timestamp)

        return True

    def get_average_reading(self, sensor_type):
        total = 0
        count = 0

        for sensor in self.sensors:
            if sensor.sensor_type == sensor_type:
                total += sensor.get_latest_reading()["value"]
                count += 1

        return total / count

sensors = [
    Sensor("S001", "TEMPERATURE", "V001"),
    Sensor("S002", "BATTERY", "V001"),
    Sensor("S003", "TEMPERATURE", "V002"),
    Sensor("S004", "BATTERY", "V002"),
    Sensor("S005", "TEMPERATURE", "V003"),
    Sensor("S006", "GPS", "V003")
]

sensors[0].add_reading(45, "2026-11-29 10:00:00")
sensors[1].add_reading(85, "2026-11-29 10:00:00")
sensors[2].add_reading(95, "2026-11-29 10:00:00")
sensors[3].add_reading(60, "2026-11-29 10:00:00")
sensors[4].add_reading(55, "2026-11-29 10:00:00")
sensors[5].add_reading((53.6458, -1.7850), "2026-11-29 10:00:00")

system = MonitoringSystem(sensors)

print(system.get_high_temperature_sensors(80))
print(system.get_vehicle_readings("V001"))
print(system.get_average_reading("TEMPERATURE"))