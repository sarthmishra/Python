s = str(input("Enter the String: "))
#char_arr = list(s)
words = s.split()
arr = list(s)
count = 0
for i in range(len(arr)):
    count+=1

print(count)
print("Number of words:", len(words))
print(s.upper())

