import csv
data = [
    ["sarth",23,"noida"],
    ["parth",22,"new york"],
    ["shourya",19,"shimla"]
]
with open('file.csv','w', newline = '') as csv_file:
    csv_writer = csv.writer(csv_file)
    csv_writer.writerows(data)

with open('file.csv','r',newline = '') as csv_file:
    csv_reader = csv.reader(csv_file)
    for row in csv_reader:
        print(row)