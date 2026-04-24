import example
from abc import ABC, abstractmethod

class House:
    a = 5 # Class variable
    # Constructor
    def __init__(self, landArea, price, no_of_rooms):
        House.a += 1 # Accessing class variable
        self.landArea = landArea # Instance variable
        self.no_of_rooms = no_of_rooms # Instance variable
        self.price = price # Instance variable
        self.__locker_room_available = True # Private variable
        self.__account_balance = 1000

    def display_info(self):
        print(f"Land Area: {self.landArea}, Price: {self.price}, Number of Rooms: {self.no_of_rooms}, Locker Room Available: {self.__locker_room_available}")


    def set_account_balance(self, balance):
        if balance < 0:
            print("Balance cannot be negative.")
        else:
            self.__account_balance = balance

    def get_account_balance(self):
        return self.__account_balance


class B(ABC):
    @abstractmethod
    def method1(self):
        pass

class C(B):
    def method1(self):
        print("Method1 implemented in class C")


# Method overriding -> Runtime polymorphism
# Method overloading -> Compile time polymorphism
def add(x, y):
    return x + y

def add(x, y, z):
    return x + y + z



class DataCleaner:
    @staticmethod
    def clean(students):

        for student in students:
            for key in student:
                student[key] = student[key].strip().title()

        return students


if __name__ == "__main__":
    dataCleaner = DataCleaner()
    students = [
        {"name": " alice ", "math": " 85 ", "science": " 90 "},
        {"name": " bob ", "math": " 78 ", "science": " 88 "}
    ]
    cleaned_students = DataCleaner.clean(students)

    for student in cleaned_students:
        print(student)
