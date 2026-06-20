s= str(input("Enter String: "))
freq = {}
for c in s:
    if c in freq:
        freq[c] += 1
    else:
        freq[c] = 1

for c in s:
    if freq[c] > 1:
        print(f"First char with freq 1 is : {c}")
    break
else:
    print("No non-repeating character found.")