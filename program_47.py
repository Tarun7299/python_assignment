
# Program 47: Sum of Odd Numbers in a List

# Approach 1: Using a regular function
def regular_function(nums):
    return sum(filter(lambda x: x % 2 != 0, nums))


# Approach 2: Using list comprehension
def list_comprehension(nums):
    odd_numbers = [x for x in nums if x % 2 != 0]
    return sum(odd_numbers)


# Approach 3: Using a user-defined function
def user_defined_function(nums):
    total = 0

    for num in nums:
        if num % 2 != 0:
            total += num

    return total


nums = list(map(int, input("Enter list elements: ").split()))

print("Using Regular Function:", regular_function(nums))
print("Using List Comprehension:", list_comprehension(nums))
print("Using User-Defined Function:", user_defined_function(nums))
