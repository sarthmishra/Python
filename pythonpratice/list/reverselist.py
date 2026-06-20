arr = [1,3,5,7,9]
"""arr.reverse()
rev = list(reversed(arr))
print(rev)
print(arr)
rev1 = arr[::-1]
print(rev1)"""
revi = []
for i in range(len(arr)-1,-1,-1):
    revi.append(arr[i])

print(revi)

