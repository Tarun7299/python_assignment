
# Program 42: House Robber

def rob_houses(nums):
    previous = 0
    current = 0

    for money in nums:
        previous, current = current, max(current, previous + money)

    return current


nums = list(map(int, input("Enter house amounts: ").split()))

print("Maximum Money:", rob_houses(nums))
