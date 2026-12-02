
maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

n = len(maze)
solution = [[0] * n for _ in range(n)]

def is_safe(x, y):
    return (
        0 <= x < n and
        0 <= y < n and
        maze[x][y] == 1 and
        solution[x][y] == 0
    )

def solve_maze(x, y):
    if x == n - 1 and y == n - 1:
        solution[x][y] = 1
        return True

    if is_safe(x, y):
        solution[x][y] = 1

        # Down, Right, Up, Left
        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]

        for dx, dy in directions:
            if solve_maze(x + dx, y + dy):
                return True

        # Backtrack
        solution[x][y] = 0

    return False


if maze[0][0] == 1 and maze[n-1][n-1] == 1 and solve_maze(0, 0):
    print("Solution Path:")
    for row in solution:
        print("".join(map(str, row)))
else:
    print("No solution exists")
