from abc import ABCMeta, abstractmethod, ABC
import csv
import json

class DataReader(ABC):
    @abstractmethod
    def read(self):
        pass

class CSVReader(DataReader):

    def __init__(self, file_path):
        self.file_path = file_path

    def read(self):
        data = []

        with open(self.file_path) as file:
            reader = csv.DictReader(file)

            for row in reader:
                data.append(row)

        return data


class DataCleaner:

    @staticmethod
    def clean(students):

        for student in students:
            for key in student:
                student[key] = student[key].strip().title()

        return students


class DuplicateRemover:

    @staticmethod
    def remove(students):

        students_tuples = []

        for student in students:
            student_tuple = tuple(student.items())
            students_tuples.append(student_tuple)

        unique_students = set(students_tuples)

        return [dict(student) for student in unique_students]


class MarksCalculator:

    SUBJECTS = {'math', 'science', 'english', 'history', 'computer_science'}

    @classmethod
    def calculate(cls, students):

        for student in students:

            total_marks = 0

            for key in student:

                if key in cls.SUBJECTS:
                    total_marks += int(student[key])

            student['total_marks'] = total_marks

        return students


class JSONWriter:

    def __init__(self, file_path):
        self.file_path = file_path

    def write(self, data):

        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)


class StudentPipeline:

    def __init__(self, input_file, output_file):

        self.reader = CSVReader(input_file)
        self.writer = JSONWriter(output_file)

    def run(self):

        students = self.reader.read()

        students = DataCleaner.clean(students)

        students = DuplicateRemover.remove(students)

        students = MarksCalculator.calculate(students)

        self.writer.write(students)

        print("Pipeline success 📦")


# Execution

if __name__ == "__main__":
    try:
        pipeline = StudentPipeline("students.csv", "output.json")
        pipeline.run()
    except Exception as e:
        print(f"Pipeline failed with error: {e}")