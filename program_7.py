
# Program 7: Minimize Maximum Consecutive Zeros

from itertools import combinations

def max_consecutive_zeros(binary):
    return max(map(len, binary.split('1'))) if '1' in binary else len(binary)


def generate_strings(L, K):
    results = []

    for positions in combinations(range(L), K):
        binary = ['0'] * L

        for pos in positions:
            binary[pos] = '1'

        results.append(''.join(binary))

    return results


L, K = map(int, input("Enter L and K: ").split())

if not (1 <= L <= 15 and 0 <= K <= L):
    print("Invalid input")
else:
    strings = generate_strings(L, K)

    print("Possible Strings:")

    minimum = float('inf')
    optimal = []

    for binary in strings:
        zero_count = max_consecutive_zeros(binary)
        print(binary, "-> max zeros =", zero_count)

        if zero_count < minimum:
            minimum = zero_count
            optimal = [binary]
        elif zero_count == minimum:
            optimal.append(binary)

    print("Optimal Arrangement(s):", ', '.join(optimal))
    print("Minimum Longest Zero Block:", minimum)
