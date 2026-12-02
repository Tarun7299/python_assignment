
# Program 44: Rotate Image 90 Degrees Clockwise

def rotate_image(matrix):
    n = len(matrix)

    # Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = (
                matrix[j][i], matrix[i][j]
            )

    # Reverse each row
    for row in matrix:
        row.reverse()

    return matrix


n = int(input("Enter matrix size: "))

matrix = []

for i in range(n):
    row = list(map(int, input(f"Enter row {i + 1}: ").split()))
    matrix.append(row)

rotate_image(matrix)

print("Rotated Matrix:")
for row in matrix:
    print(row)
