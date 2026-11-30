
# Name: James Patrick Cabaluna
# Section: IV-BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: December 1, 2026


# Main Program
def main():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    # Create a Subject object
    subject = Subject("ELEC4", "Special Topics on Web and Mobile 2")

    print("\n===== SUBJECT INFORMATION =====")
    subject.display_subject()

    # Create a Section object
    section = Section("IV-BSIT-C")

    # Create at least three Student objects
    student1 = Student("2026-001", "James Patrick Cabaluna", "BSIT", 86)
    student2 = Student("2026-002", "Aaron Legayo", "BSIT", 92)
    student3 = Student("2026-003", "Cristopherson Domantay", "BSIT", 95)

    # Add students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Update one student's information
    print("\n===== UPDATE STUDENT =====")
    student2.update_information("Aaron Daniel Legayo", "BSIT")

    # Update the student's private grade
    student2.set_grade(96)

    # Display all students
    section.display_students()


# Student Class
class Student:

    # Initialize student information
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0

        self.set_grade(grade)

    # Method to display student information
    def display_student(self):
        print("--------------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Grade:", self.get_grade())

    # Method to update student information
    def update_information(self, new_name, new_course):
        self.name = new_name
        self.course = new_course

        print("Student information updated successfully!")

    # Method to read the private grade
    def get_grade(self):
        return self.__grade

    # Method to change the private grade
    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
            return True
        else:
            print("Error: Grade must be between 0 and 100.")
            return False


# Subject Class
class Subject:

    # Initialize subject information
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    # Method to display subject information
    def display_subject(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)


# Section Class
class Section:

    # Initialize section information
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Method to add a student to the section
    def add_student(self, student):
        self.students.append(student)

    # Method to display all students in the section
    def display_students(self):
        print("\n===== SECTION:", self.section_name, "=====")
        print("Total Students:", len(self.students))

        for student in self.students:
            student.display_student()


# Run the Program
if __name__ == "__main__":
    main()
