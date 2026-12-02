
# Program 33: Plus One

def plus_one(digits):
    for i in range(len(digits) - 1, -1, -1):

        if digits[i] < 9:
            digits[i] += 1
            return digits

        digits[i] = 0

    return [1] + digits


digits = list(map(int, input("Enter digits separated by spaces: ").split()))

print("Result:", plus_one(digits))
