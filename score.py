score = input("The score is ")
if int(score) > 90:
    print(f"The grade is A:  {score}")
elif 70<int(score)<90:
    print(f"The grade is B:  {score}")
elif 50 < int(score) < 70:
    print(f"The grade is C:  {score}")
else:
    print(f"The grade is D:  {score}")
