def single_number(nums):
    result = 0

    for num in nums:
        result = result ^ num

    return result

nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
answer = single_number(nums)
print("Single number is:", answer)
