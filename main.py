
from student_functions import (
    load_data,
    add_student,
    search_student,
    update_student,
    delete_student,
    generate_report,
    display_all_students
)


def main():
    students = load_data()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Generate Report Card")
        print("6. Display All Students")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student(students)

            elif choice == 2:
                search_student(students)

            elif choice == 3:
                update_student(students)

            elif choice == 4:
                delete_student(students)

            elif choice == 5:
                generate_report(students)

            elif choice == 6:
                display_all_students(students)

            elif choice == 7:
                print("Exiting the program.")
                break

            else:
                print("Invalid choice. Please select 1 to 7.")

        except ValueError:
            print("Please enter a valid menu number.")


if __name__ == "__main__":
    main()
