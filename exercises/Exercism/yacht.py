from functools import total_ordering

# Score categories.
# Change the values as you see fit.
YACHT = "yacht"
ONES = 1
TWOS = 2
THREES = 3
FOURS = 4
FIVES = 5
SIXES = 6
FULL_HOUSE = "full house"
FOUR_OF_A_KIND = "four of a kind"
LITTLE_STRAIGHT = "little straight"
BIG_STRAIGHT = "big straight"
CHOICE = "choice"


def score(dice, category):

    dice = sorted(dice)
    print(dice,category)

    total = 0
    amount_dict = {}

    for num in dice:
        if isinstance(category, int):
            if num == category:
                total += num

        elif category == "choice":
            total = sum(dice)

        else:
            if num not in amount_dict:
                amount_dict[num] = 1
            else:
                amount_dict[num] += 1

    if not amount_dict:
        return total

    print(amount_dict)

    values = amount_dict.values()
    print(category, values)

    if category == "yacht" and 5 in values:
        total += 50

    elif category == "full house" and (2 in values and 3 in values):
        for num, amount in amount_dict.items():
            total += num * amount

    elif category == "four of a kind" and (4 in values or 5 in values):
        for num, amount in amount_dict.items():
            if amount >= 4:
                total += num * 4

    elif category == "little straight" and dice == [1,2,3,4,5]:
        total += 30

    elif category == "big straight" and dice == [2,3,4,5,6]:
        total += 30

    return total


print(score([2, 2, 2, 2, 2], FULL_HOUSE))