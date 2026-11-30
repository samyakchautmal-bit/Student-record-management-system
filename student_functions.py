
import json
import os

FILE_NAME = "students.json"


def load_data():
    if not os.path.exists(FILE_NAME):
        return {}

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return data
    except (json.JSONDecodeError, OSError):
        print("Error loading student data.")
        return {}


def save_data(students):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
        print("Data saved successfully.")
    except OSError:
        print("Error saving data.")


def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg >= 40:
        return "E"
    else:
        return "F"


def add_student(students):
    roll = input("Enter roll number: ").strip()

    if roll in students:
        print("Student already exists.")
        return

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    try:
        marks = []
        for i in range(3):
            mark = float(input(f"Enter marks for subject {i + 1}: "))
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return
            marks.append(mark)

        attendance = float(input("Enter attendance percentage: "))
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100.")
            return

        students[roll] = {
            "name": name,
            "marks": marks,
            "attendance": attendance
        }

        save_data(students)
        print("Student added successfully.")

    except ValueError:
        print("Please enter valid numeric values.")


def search_student(students):
    roll = input("Enter roll number to search: ").strip()

    if roll in students:
        student = students[roll]
        print("\nStudent Details")
        print("Roll Number:", roll)
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("Attendance:", student["attendance"], "%")
        print("Average:", calculate_average(student["marks"]))
        print("Grade:", calculate_grade(calculate_average(student["marks"])))
    else:
        print("Student not found.")


def update_student(students):
    roll = input("Enter roll number to update: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    student = students[roll]

    new_name = input("Enter new name (leave blank to keep old): ").strip()
    if new_name:
        student["name"] = new_name

    try:
        print("Enter new marks or -1 to keep old marks.")
        new_marks = []

        for i in range(3):
            mark = float(input(f"Subject {i + 1}: "))
            if mark == -1:
                new_marks.append(student["marks"][i])
            elif 0 <= mark <= 100:
                new_marks.append(mark)
            else:
                print("Invalid marks.")
                return

        student["marks"] = new_marks

        attendance = float(input("Enter new attendance (-1 to keep old): "))
        if attendance == -1:
            pass
        elif 0 <= attendance <= 100:
            student["attendance"] = attendance
        else:
            print("Invalid attendance.")
            return

        save_data(students)
        print("Student updated successfully.")

    except ValueError:
        print("Please enter valid numeric values.")


def delete_student(students):
    roll = input("Enter roll number to delete: ").strip()

    if roll in students:
        del students[roll]
        save_data(students)
        print("Student deleted successfully.")
    else:
        print("Student not found.")


def generate_report(students):
    roll = input("Enter roll number for report: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    student = students[roll]
    avg = calculate_average(student["marks"])
    grade = calculate_grade(avg)

    print("\n========== REPORT CARD ==========")
    print("Roll Number:", roll)
    print("Name:", student["name"])
    for i, mark in enumerate(student["marks"], start=1):
        print(f"Subject {i} Marks:", mark)
    print("Average Marks:", round(avg, 2))
    print("Grade:", grade)
    print("Attendance:", student["attendance"], "%")
    print("================================")


def display_all_students(students):
    if not students:
        print("No student records available.")
        return

    print("\n--- All Student Records ---")

    for roll, student in sorted(students.items()):
        avg = calculate_average(student["marks"])
        print(
            f"Roll: {roll} | Name: {student['name']} | "
            f"Average: {avg:.2f} | Grade: {calculate_grade(avg)} | "
            f"Attendance: {student['attendance']}%"
        )
