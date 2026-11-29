
class DroneFleet:

    def __init__(self):
        self.collection = {}

    def add_drone(self, drone_id, min_frequency, max_frequency):
        if drone_id in self.collection:
            raise ValueError("Drone id already in fleet")
        radio = RadioModule(min_frequency, max_frequency)
        self.collection[drone_id] = radio

    def get_drone(self, drone_id):
        if drone_id not in self.collection:
            raise KeyError("Drone not found")
        return self.collection[drone_id]

    def find_drones_in_range(self, lower_frequency, upper_frequency):
        drones_in_range = []
        for drone in self.collection:
            frequency = self.collection[drone].get_frequency()
            if frequency is not None and lower_frequency <= frequency <= upper_frequency:
                drones_in_range.append(drone)
        return drones_in_range

class RadioModule:

    def __init__(self, min_frequency, max_frequency):
        self.min_frequency = min_frequency
        self.max_frequency = max_frequency
        self.current_frequency = None

    def set_frequency(self, frequency):
        if self.min_frequency <= frequency <= self.max_frequency:
            self.current_frequency = frequency
        else:
            raise ValueError("Input out of range")

    def get_frequency(self):
        return self.current_frequency


fleet = DroneFleet()

fleet.add_drone("DRONE001", 400, 500)
fleet.add_drone("DRONE002", 420, 480)
fleet.add_drone("DRONE003", 420, 480)
fleet.add_drone("DRONE004", 435, 480)
fleet.add_drone("DRONE005", 440, 480)
fleet.add_drone("DRONE006", 420, 480)


drone1 = fleet.get_drone("DRONE001")
drone2 = fleet.get_drone("DRONE002")
drone3 = fleet.get_drone("DRONE003")
drone4 = fleet.get_drone("DRONE004")
drone5 = fleet.get_drone("DRONE005")
drone6 = fleet.get_drone("DRONE006")

drone1.set_frequency(450)
drone2.set_frequency(420)
drone3.set_frequency(435)
drone4.set_frequency(440)
drone5.set_frequency(450)
drone6.set_frequency(455)

print(drone1.get_frequency())
print(drone2.get_frequency())
print(drone3.get_frequency())
print(drone4.get_frequency())
print(drone5.get_frequency())
print(drone6.get_frequency())

print(fleet.find_drones_in_range(430, 450))


# radio = RadioModule(400, 500)
#
# radio.set_frequency(450)
#
# print(radio.get_frequency())
# # 450
#
# radio.set_frequency(550)
# # Should reject the frequency