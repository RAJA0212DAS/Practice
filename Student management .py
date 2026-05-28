import json
import os

FILE = 'students.json'

# Load data from file
def load_data():
    if os.path.exists(FILE):
        with open(FILE, 'r') as f:
            return json.load(f)
    return {}   # return empty dictionary if file not found


# Save data to file
def save_data(data):
    with open(FILE, 'w') as f:
        json.dump(data, f, indent=4)


# Calculate grade
def calculate_grade(marks):

    if marks >= 90:
        return 'A+'

    elif marks >= 80:
        return 'A'

    elif marks >= 70:
        return 'B'

    elif marks >= 60:
        return 'C'

    elif marks >= 50:
        return 'D'

    else:
        return 'F'


# Add student
def add_student(data):

    roll = input("Enter Roll No.: ")
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))

    grade = calculate_grade(marks)

    data[roll] = {
        'name': name,
        'marks': marks,
        'grade': grade
    }

    print("Student added successfully!\n")


# Update student
def update_student(data):

    roll = input("Enter Roll No. to update: ")

    if roll in data:

        name = input("Enter new Name: ")
        marks = int(input("Enter new Marks: "))

        grade = calculate_grade(marks)

        data[roll] = {
            'name': name,
            'marks': marks,
            'grade': grade
        }

        print("Record updated successfully!\n")

    else:
        print("Student not found!\n")


# Delete student
def delete_student(data):

    roll = input("Enter Roll No. to delete: ")

    if roll in data:
        del data[roll]
        print("Record deleted successfully!\n")

    else:
        print("Student not found!\n")


# Display all students
def display_all(data):

    if not data:
        print("No records found!\n")
        return

    print(f"{'Roll No.':<10} {'Name':<15} {'Marks':<10} {'Grade':<6}")
    print("-" * 45)

    for roll, info in data.items():

        print(
            f"{roll:<10} "
            f"{info['name']:<15} "
            f"{info['marks']:<10} "
            f"{info['grade']:<6}"
        )

    print()


# Main menu
def main():

    data = load_data()

    while True:

        print("------ STUDENT MANAGEMENT SYSTEM ------")

        print("1. Add Student")
        print("2. Update Records")
        print("3. Delete Student")
        print("4. Calculate Marks and Grades")
        print("5. Display All Records")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        # Add Student
        if choice == '1':
            add_student(data)

        # Update Student
        elif choice == '2':
            update_student(data)

        # Delete Student
        elif choice == '3':
            delete_student(data)

        # Calculate Grade
        elif choice == '4':

            roll = input("Enter Roll No.: ")

            if roll in data:

                marks = data[roll]['marks']
                grade = data[roll]['grade']

                print(f"Marks: {marks}, Grade: {grade}\n")

            else:
                print("Student not found!\n")

        # Display All
        elif choice == '5':
            display_all(data)

        # Exit
        elif choice == '6':

            save_data(data)

            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.\n")


# Run program
if __name__ == "__main__":
    main()