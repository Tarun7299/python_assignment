
# Program 15: Reverse Bits of a 32-bit Integer

def reverse_bits(n):
    result = 0

    for i in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1

    return result


n = int(input("Enter a number: "))

print("Reversed Bits:", reverse_bits(n))
