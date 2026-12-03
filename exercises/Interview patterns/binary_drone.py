
def binary_search(drones, target_frequency):

    left = 0
    right = len(drones) - 1
    current_index = None

    while left <= right:

        mid = (left + right) // 2
        current_frequency = drones[mid][1]

        if current_frequency == target_frequency:
            current_index = mid
            right = mid - 1

        elif current_frequency < target_frequency:

            left = mid + 1

        elif current_frequency > target_frequency:

            right = mid - 1
    return current_index


def insertion_binary_search(frequencies, insertion):

    left = 0
    right = len(frequencies) - 1

    while left <= right:

        mid = (left + right) // 2

        if insertion == frequencies[mid]:
            right = mid - 1

        elif frequencies[mid] < insertion:
            left = mid + 1

        else:
            right = mid - 1

    return left

drones = [
    ("Drone1", 150),
    ("Drone2", 150),
    ("Drone3", 200),
    ("Drone4", 250),
    ("Drone5", 300),
    ("Drone6", 350),
    ("Drone7", 400)
]

list_of_frequencies = [100, 150, 200, 250, 300, 350]
print(insertion_binary_search(list_of_frequencies, 210))
print(binary_search(drones, 150))