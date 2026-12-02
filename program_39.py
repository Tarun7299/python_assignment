
# Program 39: Matrix Chain Multiplication

def matrix_chain_order(p):
    n = len(p) - 1

    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):

        for i in range(n - length + 1):
            j = i + length - 1

            dp[i][j] = float('inf')

            for k in range(i, j):

                cost = (
                    dp[i][k]
                    + dp[k + 1][j]
                    + p[i] * p[k + 1] * p[j + 1]
                )

                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    def parenthesize(i, j):
        if i == j:
            return f"A{i + 1}"

        k = split[i][j]

        return (
            "("
            + parenthesize(i, k)
            + " x "
            + parenthesize(k + 1, j)
            + ")"
        )

    sequence = []

    def show_steps(i, j):
        if i == j:
            return f"A{i + 1}"

        k = split[i][j]

        left = show_steps(i, k)
        right = show_steps(k + 1, j)

        cost = p[i] * p[k + 1] * p[j + 1]

        sequence.append(
            f"({left} x {right}) -> cost = {cost}"
        )

        return f"({left} x {right})"

    optimal = parenthesize(0, n - 1)
    show_steps(0, n - 1)

    return dp[0][n - 1], optimal, sequence


dimensions = list(map(int, input("Enter matrix dimensions: ").split()))

cost, order, sequence = matrix_chain_order(dimensions)

print("Minimum Cost:", cost)
print("Optimal Parenthesization:", order)

print("Multiplication Sequence:")

for i, step in enumerate(sequence, 1):
    print(f"Step {i}:", step)
