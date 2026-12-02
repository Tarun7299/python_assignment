
# Program 24: Closest Pair of Points

import math

def closest_pair(points):
    points = [(x, y, i) for i, (x, y) in enumerate(points)]
    points.sort(key=lambda p: (p[0], p[1]))

    def distance_squared(p1, p2):
        return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2

    def solve(px):
        if len(px) <= 3:
            best = float('inf')

            for i in range(len(px)):
                for j in range(i + 1, len(px)):
                    best = min(best, distance_squared(px[i], px[j]))

            return best, sorted(px, key=lambda p: p[1])

        mid = len(px) // 2
        left = px[:mid]
        right = px[mid:]
        mid_x = right[0][0]

        left_ids = {p[2] for p in left}

        d1, left_y = solve(left)
        d2, right_y = solve(right)

        best = min(d1, d2)

        merged_y = sorted(left_y + right_y, key=lambda p: p[1])

        strip = [p for p in merged_y
                 if (p[0] - mid_x) ** 2 < best]

        for i in range(len(strip)):
            j = i + 1

            while j < len(strip):
                if (strip[j][1] - strip[i][1]) ** 2 >= best:
                    break

                best = min(best, distance_squared(strip[i], strip[j]))
                j += 1

        return best, merged_y

    result, _ = solve(points)
    return math.sqrt(result)


n = int(input("Enter number of points: "))

points = []

for i in range(n):
    x, y = map(float, input(f"Enter point {i + 1} (x y): ").split())
    points.append((x, y))

if n < 2:
    print("At least two points are required.")
else:
    print("Minimum Distance:", closest_pair(points))
