import csv

# 1st way of handling csv files
def read_csv():
    data = []

    with open('students.csv', 'r') as file:
        for line in file:
            row = []
            for item in line.strip().split(','):
                row.append(item.strip())

            data.append(row)
    return data

# print(read_csv())





# 2nd way of handling csv files
def read_csv_reader():
    data = []

    with open('students.csv', 'r') as file:
        reader = csv.reader(file)

        for row in reader:
            data.append(row)

    return data








# 3rd way of handling csv files
def read_csv_dict():

    data = []
    score = 0
    with open("students.csv") as file:

        reader = csv.DictReader(file)

        for row in reader:
            for key in row:
                row[key] = row[key].strip()
                if key == 'score':
                    score += int(row[key])
            data.append(row)

    print(f"Total score: {score}")
    return data

# print(read_csv())
# print(read_csv_reader())
print(read_csv_dict())



"""
"        → start of quoted field
Said     → actual text
""       → escaped quote (represents ")
Excellent work
""       → escaped quote (represents ")
in class
"        → end of quoted field
"""