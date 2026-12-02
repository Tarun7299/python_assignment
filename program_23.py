
# Program 23: Sum of Cubes in a Given Range

def sum_of_cubes(a, b):
    total = 0

    for num in range(a, b + 1):
        total += num ** 3

    return total


a, b = map(int, input("Enter starting and ending numbers: ").split())

print("Sum of Cubes:", sum_of_cubes(a, b))
