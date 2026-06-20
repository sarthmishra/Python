n = int(input("Enter the year : "))
if n % 4 == 0 and n % 100 != 0  or n % 400 == 0:
    print(f"Year is leap year{n}")
else:
    print("Year is not a leap year")