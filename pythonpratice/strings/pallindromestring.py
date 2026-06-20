s = str(input("Enter the String: "))
original = s
rev = ""
for c in s:
    rev = c + rev

if rev == original:
    print("Pallindrome: ")
else:
    print("Not a pallindrome")