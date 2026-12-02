
# Program 32: Toggle K-th Bit

def toggle_kth_bit(n, k):
    return n ^ (1 << k)


n = int(input("Enter number: "))
k = int(input("Enter bit position: "))

result = toggle_kth_bit(n, k)

print("Number after toggling bit:", result)
