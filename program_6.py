
# Program 6: Reverse Integer

def reverse_integer(x):
    sign = -1 if x < 0 else 1

    reversed_num = int(str(abs(x))[::-1]) * sign

    minimum = -(2 ** 31)
    maximum = (2 ** 31) - 1

    if reversed_num < minimum or reversed_num > maximum:
        return 0

    return reversed_num


x = int(input("Enter an integer: "))

print("Reversed Integer:", reverse_integer(x))
