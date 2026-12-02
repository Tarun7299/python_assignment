
# Program 48: Palindrome Number Using a Decorator

def palindrome_decorator(func):
    def wrapper(num):
        result = func(num)

        if result:
            print(num, "is a Palindrome")
        else:
            print(num, "is Not a Palindrome")

    return wrapper


@palindrome_decorator
def check_palindrome(num):
    return str(num) == str(num)[::-1]


num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Please enter a non-negative integer.")
else:
    check_palindrome(num)
