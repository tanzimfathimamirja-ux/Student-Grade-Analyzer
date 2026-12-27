

# ==========================================
# STUDENT GRADE ANALYZER
# Week 1 Python Project
# ==========================================

# Function to get valid marks
def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Function to calculate result
def calculate_result(marks):
    for mark in marks:
        if mark < 35:
            return "FAIL"
    return "PASS"


# Function to display student report
def display_report(student):
    print("\n" + "=" * 40)
    print("       STUDENT PERFORMANCE REPORT")
    print("=" * 40)

    print("Student Name:", student["name"])

    print("\nSubject-wise Marks:")

    for subject, marks in student["subjects"].items():
        print(f"{subject}: {marks:.2f}/100")

    print("-" * 40)
    print("Total Marks:", student["total"])
    print("Average Marks:", round(student["average"], 2))
    print("Grade:", student["grade"])
    print("Result:", student["result"])

    print("=" * 40)

    if student["result"] == "PASS":
        print("Congratulations! Keep up the good work.")
    else:
        print("Better luck next time. Keep practicing!")


# Main program
def main():
    print("=" * 40)
    print("       STUDENT GRADE ANALYZER")
    print("=" * 40)

    student_name = input("\nEnter student name: ").strip()

    while not student_name:
        print("Name cannot be empty.")
        student_name = input("Enter student name: ").strip()

    subjects = ["Python", "Java", "Mathematics", "English", "Computer Science"]

    # Dictionary to store subject-wise marks
    subject_marks = {}

    print("\nEnter marks for each subject:")

    # Loop to collect marks
    for subject in subjects:
        subject_marks[subject] = get_marks(subject)

    # Convert dictionary values into a list
    marks_list = list(subject_marks.values())

    # Calculate total and average
    total_marks = sum(marks_list)
    average_marks = total_marks / len(marks_list)

    # Calculate grade and result
    grade = calculate_grade(average_marks)
    result = calculate_result(marks_list)

    # Store all student details in a dictionary
    student = {
        "name": student_name,
        "subjects": subject_marks,
        "total": total_marks,
        "average": average_marks,
        "grade": grade,
        "result": result
    }

    # Display final report
    display_report(student)


# Run the application
if __name__ == "__main__":
    main()
