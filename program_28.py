
# Program 28: Valid Anagram

def is_anagram(s, t):
    return sorted(s) == sorted(t)


s = input("Enter first string: ")
t = input("Enter second string: ")

print("Is Anagram:", is_anagram(s, t))
