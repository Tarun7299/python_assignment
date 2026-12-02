
# Program 45: Climbing Stairs with All Patterns

def climbing_stairs(n):
    patterns = []

    def generate(remaining, current):
        if remaining == 0:
            patterns.append(current)
            return

        if remaining >= 1:
            generate(remaining - 1, current + [1])

        if remaining >= 2:
            generate(remaining - 2, current + [2])

    generate(n, [])

    return patterns


n = int(input("Enter number of stairs: "))

patterns = climbing_stairs(n)

print("Total Ways:", len(patterns))
print("Patterns:")

for pattern in patterns:
    print("+".join(map(str, pattern)))
