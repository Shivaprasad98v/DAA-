# Naive String Matching
text = input("Enter the text: ")
pattern = input("Enter the pattern: ")

positions = []
if pattern == "":
    positions = list(range(len(text) + 1))
else:
    for i in range(len(text) - len(pattern) + 1):
        if text[i:i + len(pattern)] == pattern:
            positions.append(i)

if positions:
    print("Pattern found at indices:", positions)
else:
    print("Pattern not found")
