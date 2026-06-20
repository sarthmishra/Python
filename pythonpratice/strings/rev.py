s = str(input("Enter a String: "))
"""reversed = "".join(reversed(s))"""
reverse = " "
for c in s:
    reverse = c + reverse

print(reverse)