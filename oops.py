from abc import ABC, abstractmethod

# 🔹 Abstraction
class Person(ABC):

    def __init__(self, name, age):
        # 🔹 Encapsulation (protected variables)
        self._name = name
        self._age = age

    @abstractmethod
    def get_details(self):
        pass


# 🔹 Inheritance
class Student(Person):

    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    # 🔹 Method Overriding (Polymorphism)
    def get_details(self):
        return f"Student Name: {self._name}, Age: {self._age}, Roll No: {self.roll_no}"

    # 🔹 Method Overloading (using default arguments)
    def calculate_marks(self, m1, m2, m3=0):
        return m1 + m2 + m3


class Teacher(Person):

    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # 🔹 Method Overriding (Polymorphism)
    def get_details(self):
        return f"Teacher Name: {self._name}, Age: {self._age}, Subject: {self.subject}"


# 🔹 Objects creation
s1 = Student("Ravi", 20, 101)
t1 = Teacher("Anita", 35, "Maths")

# 🔹 Accessing methods
print(s1.get_details())
print("Total Marks:", s1.calculate_marks(50, 60))
print("Total Marks (with 3 subjects):", s1.calculate_marks(50, 60, 70))

print("----------------")

print(t1.get_details())
