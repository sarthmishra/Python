arr = [1,3,4,4,5,7,9]
"""freq = {}
for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for c in arr:

    if freq[c] > 1:
        print(f"The freq of {c} is {freq[c]}")"""
    
"""freq = {}

for i in arr:
    freq[i] = freq.get(i, 0) + 1

print(freq)"""

arr = list(set(arr))
print(arr)

unique = list(dict.fromkeys(arr))

print(unique)