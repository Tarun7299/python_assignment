
# Program 18: Maximum Product Subarray

def max_product(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]

    for num in nums[1:]:
        if num < 0:
            max_product, min_product = min_product, max_product

        max_product = max(num, max_product * num)
        min_product = min(num, min_product * num)

        result = max(result, max_product)

    return result


nums = list(map(int, input("Enter array elements: ").split()))

print("Maximum Product:", max_product(nums))
