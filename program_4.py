
# Program 4: Decode Ways with Pattern Generation

def decode_ways(s):
    results = []

    def backtrack(index, current):
        if index == len(s):
            results.append(current)
            return

        if s[index] == '0':
            return

        # Decode one digit
        num = int(s[index])
        letter = chr(64 + num)
        backtrack(index + 1, current + letter)

        # Decode two digits
        if index + 1 < len(s):
            num = int(s[index:index + 2])

            if 10 <= num <= 26:
                letter = chr(64 + num)
                backtrack(index + 2, current + letter)

    backtrack(0, "")
    return results


s = input("Enter the encoded string: ")

decoded = decode_ways(s)

print("Total Ways:", len(decoded))
print("Decoded Strings:")

if decoded:
    for word in decoded:
        print(word)
else:
    print("None")
