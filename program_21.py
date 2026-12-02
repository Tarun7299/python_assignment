
# Program 21: Number of 1 Bits

def count_set_bits(n):
    count = 0

    while n:
        count += n & 1
        n >>= 1

    return count


n = int(input("Enter a positive integer: "))

print("Number of 1 Bits:", count_set_bits(n))
