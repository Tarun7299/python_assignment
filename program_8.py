
# Program 8: Merge Triplets to Form Target Triplet

def merge_triplets(triplets, target):
    merged = [False, False, False]
    valid_triplets = []

    for triplet in triplets:
        if any(triplet[i] > target[i] for i in range(3)):
            continue

        valid_triplets.append(triplet)

        for i in range(3):
            if triplet[i] == target[i]:
                merged[i] = True

    return all(merged), valid_triplets


triplets = eval(input("Enter triplets: "))
target = eval(input("Enter target triplet: "))

result, valid = merge_triplets(triplets, target)

print("Valid Triplets:", valid)
print("Can Form Target:", result)
