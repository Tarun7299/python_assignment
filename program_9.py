
# Program 9: Palindromic Substrings with Pattern Listing

def find_palindromes(s):
    result = []

    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            result.append(s[left:right + 1])
            left -= 1
            right += 1

    for i in range(len(s)):
        expand(i, i)
        expand(i, i + 1)

    return result


s = input("Enter a string: ")

palindromes = find_palindromes(s)

print("Total Count:", len(palindromes))
print("Palindromic Substrings:")

for word in palindromes:
    print(word)
