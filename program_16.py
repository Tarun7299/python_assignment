
# Program 16: Separate Letters and Numbers

def separate_letters_numbers(s):
    letters = ""
    digits = ""

    for ch in s:
        if ch.isalpha():
            letters += ch
        elif ch.isdigit():
            digits += ch

    return [letters, digits]


s = input("Enter a string: ")

result = separate_letters_numbers(s)

print("Result:", result)
