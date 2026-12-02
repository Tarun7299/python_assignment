
# Program 11: Missing Number

def find_missing_number(nums):
    n = len(nums)

    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)

    return expected_sum - actual_sum


nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

result = find_missing_number(nums)

print("Missing Number:", result)
