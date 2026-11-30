
# Name: James Patrick Cabaluna
# Section: IV-BSIT-C
# Activity: P8 - Inheritance and Polymorphism
# Date: November 30, 2026


# Main Program
def main():
    print("\n===== INHERITANCE AND POLYMORPHISM =====")

    # Create objects from different classes
    person1 = Person("James Patrick", 21)
    student1 = Student("Aaron Legayo", 21, "2026-001", "BSIT")
    teacher1 = Teacher("Kevin Vila", 26, "T-001", "Programming")

    # Place different objects in one list
    people = [person1, student1, teacher1]

    # Demonstrate polymorphism
    print("\n===== PEOPLE INFORMATION =====")

    for person in people:
        person.introduce()


# Parent Class
class Person:

    # Initialize common attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to introduce a person
    def introduce(self):
        print("--------------------------------")
        print("Hello! My name is", self.name)
        print("Age:", self.age)


# Child Class: Student
class Student(Person):

    # Initialize student attributes using super()
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override the introduce() method
    def introduce(self):
        print("--------------------------------")
        print("Hello! I am a student.")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


# Child Class: Teacher
class Teacher(Person):

    # Initialize teacher attributes using super()
    def __init__(self, name, age, teacher_id, subject):
        super().__init__(name, age)
        self.teacher_id = teacher_id
        self.subject = subject

    # Override the introduce() method
    def introduce(self):
        print("--------------------------------")
        print("Hello! I am a teacher.")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Teacher ID:", self.teacher_id)
        print("Subject:", self.subject)


# Run the Program
if __name__ == "__main__":
    main()


# Explanation:
# This program demonstrates inheritance because Student and Teacher
# inherit the common attributes and methods from the Person class.
# The super() function initializes the name and age attributes from
# the parent class. Method overriding allows Student and Teacher
# to provide their own versions of the introduce() method.
# Polymorphism is demonstrated by placing different objects in one
# list and calling introduce() on each object.
