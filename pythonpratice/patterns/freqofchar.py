s = str(input("Enter a string :"))
freq={}
for c in s:
    if c in freq:
        freq[c] += 1
    else:
        freq[c] = 1

for key,value in freq.items():
    print(key, ":",value)