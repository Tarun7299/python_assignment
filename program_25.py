
# Program 25: Count Trailing Zeros in Binary

def count_trailing_zeros(n):
    if n == 0:
        return 0

    return (n & -n).bit_length() - 1


n = int(input("Enter a positive integer: "))

print("Binary Representation:", bin(n)[2:])
print("Trailing Zeros:", count_trailing_zeros(n))
