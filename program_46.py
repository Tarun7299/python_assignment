
# Program 46: Filter Characters from a String

def filter_characters(target, reference):
    reference_set = set(reference)

    result = ""

    for ch in target:
        if ch not in reference_set:
            result += ch

    return result


target = input("Enter target string: ")
reference = input("Enter reference string: ")

print("Result:", filter_characters(target, reference))
