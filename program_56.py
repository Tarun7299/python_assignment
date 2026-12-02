
l = [0, 1, 0, 2, 0, 3]

non_zeros = [x for x in l if x != 0]
zeros = [x for x in l if x == 0]

result = non_zeros + zeros

print(result)
