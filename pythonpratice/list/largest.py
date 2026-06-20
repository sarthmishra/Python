arr = [5,4,3,5,1,5]
"""largest = max(arr)
print(largest)
smallest = min(arr)
print(smallest)
"""

"""largest = arr[0]
for i in arr:
    if i > largest:
        largest = i

        print(largest)"""
largest = arr[0]
secondlar = arr[1]
for i in arr:
    if i > largest :
        secondlar = largest
        largest = i
    elif secondlar < i < largest:
        secondlar = i

print(secondlar)
print(largest)
"""if arr[0] > arr[1]:
    largest = arr[0]
    secondlar = arr[1]
else:
    largest = arr[1]
    secondlar = arr[0]

for i in arr[2:]:
    if i > largest:
        secondlar = largest
        largest = i
    elif largest > i > secondlar:
        secondlar = i

print(secondlar)"""