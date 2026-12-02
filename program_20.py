
# Program 20: Word Break with All Valid Segmentations

def word_break(s, word_dict):
    word_set = set(word_dict)
    results = []

    def backtrack(start, path):
        if start == len(s):
            results.append(" ".join(path))
            return

        for end in range(start + 1, len(s) + 1):
            word = s[start:end]

            if word in word_set:
                backtrack(end, path + [word])

    backtrack(0, [])

    return results


s = input("Enter the string: ")
word_dict = input("Enter dictionary words separated by spaces: ").split()

results = word_break(s, word_dict)

print("Can Segment:", bool(results))
print("Segmentations:")

if results:
    for result in results:
        print(result)
else:
    print("None")
