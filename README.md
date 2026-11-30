
# Student Record and Academic Management System

## Project Title
Student Record and Academic Management System – Modular Programming and Persistent Data Management

## Objective
The objective of this project is to develop a modular Python application
that manages student records, stores data permanently, calculates marks
and grades, generates report cards, and handles errors gracefully.

## Features
- Add new students
- Search students by roll number
- Update student information
- Delete student records
- Calculate average marks
- Calculate grades
- Store attendance
- Generate report cards
- Display all students
- Permanent data storage using JSON
- Exception handling for invalid input

## Technologies Used
- Python
- JSON
- File Handling
- Functions
- Exception Handling

## Project Structure

Student-Record-Management-System/
│
├── main.py
├── student_functions.py
├── students.json
└── README.md

## How to Run

1. Download or clone the repository.
2. Install Python.
3. Open the project folder.
4. Open the terminal in the project folder.
5. Run the following command:

   python main.py

## Grade System

| Average Marks | Grade |
|--------------|-------|
| 90 - 100 | A |
| 80 - 89 | B |
| 70 - 79 | C |
| 60 - 69 | D |
| 40 - 59 | E |
| Below 40 | F |

## Algorithms

### 1. Add Student
1. Start.
2. Enter the roll number.
3. Check whether the roll number already exists.
4. Enter the name, marks and attendance.
5. Validate the inputs.
6. Store the record.
7. Save the data to the JSON file.
8. Stop.

### 2. Search Student
1. Start.
2. Enter the roll number.
3. Search for the roll number in the records.
4. If found, display the student details.
5. Otherwise, display Student Not Found.
6. Stop.

### 3. Update Student
1. Start.
2. Enter the roll number.
3. Check whether the student exists.
4. Enter updated details.
5. Validate the inputs.
6. Update the record.
7. Save the data.
8. Stop.

### 4. Delete Student
1. Start.
2. Enter the roll number.
3. Check whether the student exists.
4. Delete the record if found.
5. Save the updated data.
6. Stop.

### 5. Generate Report
1. Start.
2. Enter the roll number.
3. Search for the student.
4. Calculate average marks.
5. Calculate the grade.
6. Display the report card.
7. Stop.

## Pseudocode

### Main Program

START

LOAD student records

REPEAT
    DISPLAY menu
    INPUT choice

    IF choice = 1
        ADD student
    ELSE IF choice = 2
        SEARCH student
    ELSE IF choice = 3
        UPDATE student
    ELSE IF choice = 4
        DELETE student
    ELSE IF choice = 5
        GENERATE report
    ELSE IF choice = 6
        DISPLAY all students
    ELSE IF choice = 7
        EXIT
    ELSE
        DISPLAY invalid choice
    END IF

UNTIL choice = 7

STOP

## Testing

| Test | Input | Expected Result |
|------|-------|----------------|
| Add student | Valid details | Student added |
| Duplicate roll | Existing roll | Student already exists |
| Search student | Existing roll | Student details displayed |
| Search student | Non-existing roll | Student not found |
| Update student | Existing roll | Record updated |
| Delete student | Existing roll | Record deleted |
| Marks validation | Marks above 100 | Invalid marks |
| Attendance validation | Attendance above 100 | Invalid attendance |
| Menu validation | Invalid menu input | Error message |
| Report card | Existing roll | Report displayed |

## Exception Handling
- ValueError for invalid numerical inputs
- JSONDecodeError for invalid JSON data
- OSError for file-related errors
- Validation for marks and attendance
- Validation for menu choices

## Functions Used
- load_data()
- save_data()
- add_student()
- search_student()
- update_student()
- delete_student()
- calculate_average()
- calculate_grade()
- generate_report()
- display_all_students()

## Built-in Functions Used
- sum()
- len()
- sorted()
- enumerate()
- round()

## Conclusion
This project demonstrates modular programming, functions, file handling,
data management, built-in functions, validation and exception handling
in Python. It provides a simple way to manage student academic records
and save them permanently.

## Author
Python Student Project

### 5. Delete Student Flowchart
![Delete Student](flowcharts/delete-student.png)


### 6. Grade Calculation Flowchart
![Grade Calculation](flowcharts/grade-calculation.png)


## Flowchart

Main menu flowchart:
Start → Load Data → Display Menu → Select Option → Execute Operation → Return to Menu → Exit → Stop
Add student flowchart:
Start → Enter Roll Number → Check Existing Roll → Enter Student Details → Validate → Save Data → Display Success → Stop
Grade calculation flowchart:
Start → Calculate Average → Average ≥ 90? → A → Otherwise Check Next Range → Assign Grade → Display Grade → Stop
