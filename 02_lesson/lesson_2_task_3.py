from math import ceil


def square(side):
    area = side * side
    return ceil(area)


print(square(5))
print(square(2.5))
