
# Program 38: Container With Most Water

def max_area(height):
    left = 0
    right = len(height) - 1

    maximum = 0

    while left < right:

        width = right - left
        current_height = min(height[left], height[right])

        area = width * current_height

        maximum = max(maximum, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return maximum


height = list(map(int, input("Enter heights: ").split()))

print("Maximum Water Area:", max_area(height))
