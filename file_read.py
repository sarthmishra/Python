"""with open('bool.py','r') as file:
    content = file.readlines()
   # print(content)
    for line in content:
        print(line.strip())
"""
file_path = "files.txt"
try:
    with open (file_path,'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"No file found{file_path}")
