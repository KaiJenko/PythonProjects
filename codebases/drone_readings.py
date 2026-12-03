
class DroneFleet:

    def __init__(self):
        self.drone_collection = {}
        self.drone_search = []

    def add_drone(self, drone):
        if not drone.drone_id in self.drone_collection:
            self.drone_collection[drone.drone_id] = drone
        else:
            raise ValueError("Drone id already in fleet")

    def get_drone(self, drone_id):
        return self.drone_collection.get(drone_id)

    def get_drones_in_frequency_range(self, min_frequency, max_frequency):

        for drone in self.drone_collection.values():
            self.drone_search.append([drone.get_frequency(), drone.drone_id])

        sorted_list = sorted(self.drone_search)

        lower_frequency = self.binary_search(sorted_list, min_frequency)
        upper_frequency = self.binary_search(sorted_list, max_frequency)

        return self.drone_search[lower_frequency:upper_frequency]


    def binary_search(self, numbers, target):

        left = 0
        right = len(numbers) - 1

        while left <= right:
            mid = (left + right) // 2
            if numbers[mid][0] == target:
                return mid
            elif numbers[mid][0] < target:
                left = mid + 1
            else:
                right = mid - 1
        return None




class Drone:

    def __init__(self, drone_id, radio_module):
        if isinstance(drone_id, str) and drone_id.strip() != "" and isinstance(radio_module, RadioModule):
            self.drone_id = drone_id
            self.radio_module = radio_module
        else:
            raise ValueError("Parameter incorrect")

    def set_frequency(self, frequency):
        return self.radio_module.set_frequency(frequency)

    def get_frequency(self):
        return self.radio_module.get_frequency()


class RadioModule:

    def __init__(self, min_frequency, max_frequency):

        if isinstance(min_frequency, (int, float)) and isinstance(max_frequency, (int, float)):
            if min_frequency < max_frequency:
                self.min_frequency = min_frequency
                self.max_frequency = max_frequency
                self.current_frequency = None

            else:
                raise ValueError("Values are not permitted")

    def set_frequency(self, frequency):

        if isinstance(frequency, (int, float)) and self.min_frequency <= frequency <= self.max_frequency:
            self.current_frequency = frequency
            return f"value set: {frequency}"

        return f"value not set: {frequency}"

    def get_frequency(self):

        return self.current_frequency

radio = RadioModule(100, 200)
drone = Drone("Drone1", radio)

print(drone.set_frequency(150))

print(drone.drone_id)
print(drone.get_frequency())

# radio2 = RadioModule(100, 200)
#
# print(radio2.set_frequency(150))
# print(radio2.set_frequency(250))
#
# print(radio2.get_frequency())

