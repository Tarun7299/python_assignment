
# Program 2: Find Palindromes in a Given Range
def find_palindromes(m, n):
    palindromes = []

    for num in range(m, n + 1):
        if str(num) == str(num)[::-1]:
            palindromes.append(num)

    return palindromes

m = int(input("Enter starting number: "))
n = int(input("Enter ending number: "))

result = find_palindromes(m, n)

print("Palindrome numbers:", result)
