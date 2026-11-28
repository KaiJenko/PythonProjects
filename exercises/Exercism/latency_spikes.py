
def latency(numbers):
    sorted_nums = sorted(numbers)
    abs_diff = float("inf")
    pairs = []

    for x in range(len(sorted_nums) - 1):
        print(pairs)
        total = abs(sorted_nums[x+1] - sorted_nums[x])
        sort_newpair = sorted([sorted_nums[x + 1], sorted_nums[x]])
        if total < abs_diff:
            abs_diff = total
            pairs.clear()
            pairs.append(sort_newpair)
        elif total == abs_diff:
            pairs.append(sort_newpair)
        else:
            continue

    return pairs


print(latency([4, -2, -1, 3, 6, 8, 9, 14, 2,-5]))