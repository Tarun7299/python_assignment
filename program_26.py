
# Program 26: Sum of Unique Elements

from collections import Counter

def sum_unique_elements(nums):
    frequency = Counter(nums)

    unique = [num for num in nums if frequency[num] == 1]

    return unique, sum(unique)


nums = list(map(int, input("Enter array elements: ").split()))

unique, total = sum_unique_elements(nums)

print("Unique Elements:", unique if unique else "None")
print("Sum:", total)
