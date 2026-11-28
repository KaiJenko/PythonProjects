
#input array int, pairs, start and edn maintenance window [1,2] [8, 12]
#output: index of overlapping pairs

def maintenance(numbers):

    overlap = []
    simultaneous = 0

    for x in range(len(numbers) - 1):
        count = 0
        for y in range(x+1, len(numbers)):
            print(x, count)
            if numbers[x][0] <= numbers[y][1] and numbers[y][0] <= numbers[x][1]:
                overlap.append([x, y])
                count += 1
        if count > simultaneous:
            simultaneous = count

    return overlap, simultaneous


print(maintenance([[1, 5],
    [2, 6],
    [3, 7],
    [8, 10]]))