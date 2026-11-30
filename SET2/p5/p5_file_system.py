
# Name: James Patrick Cabaluna
# Section: IV-BSIT-C
# Activity: P5 - Student Information File System
# Date: November 30, 2026


# List to store student records
students = []


# Function to load student records from file
def load_records():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                student_data = line.strip().split(",")

                if len(student_data) == 4:
                    try:
                        student = {
                            "id": student_data[0],
                            "name": student_data[1],
                            "course": student_data[2],
                            "average": float(student_data[3])
                        }

                        students.append(student)

                    except ValueError:
                        print("Warning: Invalid average found in a record.")

                else:
                    print("Warning: Invalid student record found.")

    except FileNotFoundError:
        print("No existing student records found.")


# Function to save all student records to file
def save_records():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(
                f"{student['id']},{student['name']},"
                f"{student['course']},{student['average']}\n"
            )


# Function to add a new student
def add_student():
    print("\n===== ADD STUDENT =====")

    try:
        student_id = input("Enter Student ID: ").strip()

        # Check for duplicate Student ID
        for student in students:
            if student["id"] == student_id:
                print("Error: Student ID already exists.")
                return

        full_name = input("Enter Full Name: ").strip()
        course_section = input("Enter Course/Section: ").strip()
        general_average = float(input("Enter General Average: "))

        # Validate required information
        if not student_id or not full_name or not course_section:
            print("Error: All fields are required.")
            return

        if "," in student_id or "," in full_name or "," in course_section:
            print("Error: Commas are not allowed in the information.")
            return

        if not 0 <= general_average <= 100:
            print("Error: General average must be between 0 and 100.")
            return

        student = {
            "id": student_id,
            "name": full_name,
            "course": course_section,
            "average": general_average
        }

        students.append(student)

        # Append the new record to the file
        with open("students.txt", "a") as file:
            file.write(
                f"{student['id']},{student['name']},"
                f"{student['course']},{student['average']}\n"
            )

        print("Student added successfully!")

    except ValueError:
        print("Error: Please enter a valid number for the general average.")


# Function to display all student records
def display_students():
    print("\n===== ALL STUDENT RECORDS =====")

    if not students:
        print("No student records available.")
        return

    for student in students:
        print("--------------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])


# Function to search for a student by ID
def search_student():
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("--------------------------------")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Error: Student ID not found.")


# Function to update student information
def update_student():
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("\nStudent Found!")
            print("Leave a field blank to keep its current value.")

            try:
                new_name = input(
                    f"Enter New Full Name ({student['name']}): "
                ).strip()

                new_course = input(
                    f"Enter New Course/Section ({student['course']}): "
                ).strip()

                new_average = input(
                    f"Enter New General Average ({student['average']}): "
                ).strip()

                if new_name:
                    if "," in new_name:
                        print("Error: Commas are not allowed.")
                        return
                    student["name"] = new_name

                if new_course:
                    if "," in new_course:
                        print("Error: Commas are not allowed.")
                        return
                    student["course"] = new_course

                if new_average:
                    average = float(new_average)

                    if not 0 <= average <= 100:
                        print("Error: Average must be between 0 and 100.")
                        return

                    student["average"] = average

                save_records()

                print("Student information updated successfully!")
                return

            except ValueError:
                print("Error: Please enter a valid number for the average.")
                return

    print("Error: Student ID not found.")


# Main menu
def main():
    load_records()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()
