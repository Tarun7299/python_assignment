
def getvowels(name):
    vowels = "aeiouAEIOU"

    for char in name:
        if char in vowels:
            yield char


name = input("Enter name: ")

for vowel in getvowels(name):
    print(vowel)
