arr1 = [1,3,5,7,9]
arr2 = [2,4,6,8,10]
"""arr3 = arr1 +  arr2
print(arr3)
arr1.extend(arr2)
print(arr1)"""

"""arr4 = []
for i in arr1:
    arr4.append(i)

for i in arr2:
    arr4.append(i)
print(arr4)
"""
i = 0
j = 0

merged = []
while i < len(arr1) and j < len(arr2):
    if arr1[i] < arr2[j]:
        merged.append(arr1[i])
        i+=1
    else:
        merged.append(arr2[j])
        j+=1
    
while i < len(arr1):
    merged.append(arr1[i])
    i+=1    

while j < len(arr2):
    merged.append(arr2[j])
    j+=1   

print(merged)
   
