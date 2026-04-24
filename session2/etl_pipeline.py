import csv
import json


def read_csv():

    data = []

    with open("students.csv") as file:

        reader = csv.DictReader(file)

        i = 1
        for row in reader:
            print(f"Row {i}: {row}")
            i += 1
            data.append(row)

    return data

def read_db():
    pass
try:

    # students = read_csv()
    

    # for student in students:
    #     print(student)

    # Cleaning and transforming data
    for student in students:
        for key in student:
            if key == 'name':
                student[key] = student[key].strip().title()

    students_tuples_list = []
    for student in students:
        student_tuple = tuple(student.items())
        students_tuples_list.append(student_tuple)

    unique_students = set(students_tuples_list)

    # for student in unique_students:
    #     print(dict(student))


    unique_students_dicts = [dict(student) for student in unique_students]


    subjects = {'math','science','english','history','computer_science'}

    for student in unique_students_dicts:
        total_marks = 0
        for key in student:
            if key in subjects:
                total_marks += int(student[key])
        student['total_marks'] = total_marks

    # for student in unique_students_dicts:
    #     print(student)

    with open("output.json","w") as file:

        json.dump(unique_students_dicts,file,indent=4)

    print("Pipeline success")

except Exception as e:

    print("Pipeline failed:",e)
