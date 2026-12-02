
# Program 50: Remove Elements Greater Than 20
# Using Decorator and Filter

def filter_decorator(func):
    def wrapper(nums):
        result = func(nums)
        return list(filter(lambda x: x <= 20, result))

    return wrapper


@filter_decorator
def filter_numbers(nums):
    return nums


nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

print("Filtered List:", filter_numbers(nums))
