def maxmin(integers):
    min = integers[0]
    max = integers[0]
    for integer in integers:
        if integer < min:
            min = integer
        elif integer > max:
            max = integer
    return [min, max]


print(maxmin([2, 4, 1, 0, 2, -1]))
