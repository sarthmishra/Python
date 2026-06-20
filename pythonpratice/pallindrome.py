n = int(input("Enter the Number: "))
original = n
j = 0
while n > 0:
    k = n%10
    j = j*10 + k
    n //= 10

if original == j:
    print("Pallindrome Number")
else:
    print("Not a pallindrome")