t = (4, 9, 2, 7, 1)
#print(max(t))
result = t[0]
for x in t:
    if x > result:
        result = x
print(result)