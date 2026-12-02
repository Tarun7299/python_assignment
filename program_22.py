
# Program 22: Midpoint of Line Segment

def find_midpoint(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2

    return mx, my


x1, y1 = map(float, input("Enter first point (x1 y1): ").split())
x2, y2 = map(float, input("Enter second point (x2 y2): ").split())

midpoint = find_midpoint(x1, y1, x2, y2)

print("Midpoint:", midpoint)
