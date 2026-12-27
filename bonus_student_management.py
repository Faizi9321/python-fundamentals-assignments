# ==============================================================================
# Bonus: Student Management System (Mini Project)
# Covers: Menu-driven program combining strings, lists, conditions, dictionaries, and functions (reusing calculate_grade() from Assignment 5).
# ==============================================================================
import os
import sys

# Ensure assignment5_functions can be imported regardless of working directory
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from assignment5_functions import calculate_grade


def get_valid_name():
    """Prompt until a non-empty name is entered and return it in title case."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name.title()
        print("Name cannot be empty. Please try again.")


def get_valid_marks_list(num_subjects=3):
    """Prompt for marks in num_subjects subjects, each validated between 0 and 100."""
    marks_list = []
    for i in range(1, num_subjects + 1):
        while True:
            raw = input(f"Enter marks for subject {i} (0-100): ").strip()
            try:
                score = float(raw)
            except ValueError:
                print("Invalid input. Please enter a numeric value between 0 and 100.")
                continue
            if 0 <= score <= 100:
                if score.is_integer():
                    score = int(score)
                marks_list.append(score)
                break
            print("Marks must be between 0 and 100. Please try again.")
    return marks_list


def add_student(students):
    """Option 1: Add a new student with roll number, name, and 3 subject marks."""
    roll_no = input("Enter roll number: ").strip()
    if not roll_no:
        print("Roll number cannot be empty.")
        return
    if roll_no in students:
        print(f"Error: Roll number '{roll_no}' already exists.")
        return

    name = get_valid_name()
    marks = get_valid_marks_list(3)
    students[roll_no] = {"name": name, "marks": marks}
    print(f"Student '{name}' (Roll #{roll_no}) added successfully.")


def view_all_students(students):
    """Option 2: View all students with their average and grade."""
    if not students:
        print("No students found.")
        return

    print("\n--- All Students ---")
    for roll_no, info in students.items():
        marks = info["marks"]
        avg = sum(marks) / len(marks)
        grade = calculate_grade(avg)
        print(
            f"Roll #{roll_no} | Name: {info['name']} | Marks: {marks} | "
            f"Average: {avg:.2f} | Grade: {grade}"
        )


def search_student(students):
    """Option 3: Search for a student by roll number."""
    roll_no = input("Enter roll number to search: ").strip()
    if roll_no not in students:
        print(f"Student with roll number '{roll_no}' not found.")
        return

    info = students[roll_no]
    avg = sum(info["marks"]) / len(info["marks"])
    grade = calculate_grade(avg)
    print(
        f"Found -> Roll #{roll_no} | Name: {info['name']} | Marks: {info['marks']} | "
        f"Average: {avg:.2f} | Grade: {grade}"
    )


def update_marks(students):
    """Option 4: Update a student's marks by roll number."""
    roll_no = input("Enter roll number to update marks: ").strip()
    if roll_no not in students:
        print(f"Student with roll number '{roll_no}' not found.")
        return

    print(f"Updating marks for {students[roll_no]['name']} (Roll #{roll_no}):")
    students[roll_no]["marks"] = get_valid_marks_list(3)
    print("Marks updated successfully.")


def delete_student(students):
    """Option 5: Delete a student by roll number."""
    roll_no = input("Enter roll number to delete: ").strip()
    if roll_no not in students:
        print(f"Student with roll number '{roll_no}' not found.")
        return

    removed = students.pop(roll_no)
    print(f"Deleted student '{removed['name']}' (Roll #{roll_no}).")


def show_topper(students):
    """Option 6: Show the student(s) with the highest average."""
    if not students:
        print("No students found.")
        return

    averages = {
        roll_no: sum(info["marks"]) / len(info["marks"])
        for roll_no, info in students.items()
    }
    highest_avg = max(averages.values())
    toppers = [roll_no for roll_no, avg in averages.items() if avg == highest_avg]

    for roll_no in toppers:
        info = students[roll_no]
        grade = calculate_grade(highest_avg)
        print(
            f"Topper: {info['name']} (Roll #{roll_no}) | "
            f"Average: {highest_avg:.2f} | Grade: {grade}"
        )


def main():
    """Run the Student Management System menu."""
    students = {}
    while True:
        print("\n=== Student Management System ===")
        print("1. Add a student")
        print("2. View all students")
        print("3. Search a student by roll number")
        print("4. Update a student's marks")
        print("5. Delete a student")
        print("6. Show the class topper")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_marks(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            show_topper(students)
        elif choice == "7":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 7.")


if __name__ == "__main__":
    main()
