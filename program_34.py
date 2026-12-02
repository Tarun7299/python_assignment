
# Program 34: String Transformation with Given Substring

def transform_string(s, sub):
    transformed = ""

    for ch in sub:
        if ch == 'a':
            transformed += 'z'
        else:
            transformed += chr(ord(ch) - 1)

    position = s.find(sub)

    if position == -1:
        return s

    return (
        s[:position]
        + transformed
        + s[position + len(sub):]
    )


s = input("Enter original string: ")
sub = input("Enter substring: ")

print("Transformed String:", transform_string(s, sub))
