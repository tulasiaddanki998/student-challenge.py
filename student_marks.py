import csv

# ============================================================
#              ADVANCED STUDENT MANAGEMENT
# ============================================================

# Tuple: Fixed subject names
SUBJECTS = (
    "Python",
    "Mathematics",
    "English",
    "Physics",
    "Data Analytics"
)

# Dictionary: Store student records
students = {}

PASS_MARK = 40


# ------------------------------------------------------------
# FUNCTION 1: Calculate Grade
# ------------------------------------------------------------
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


# ------------------------------------------------------------
# FUNCTION 2: Calculate Student Result
# ------------------------------------------------------------
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    highest = max(marks)
    lowest = min(marks)

    grade = calculate_grade(average)

    if all(mark >= PASS_MARK for mark in marks):
        status = "PASS"
    else:
        status = "FAIL"

    return total, average, highest, lowest, grade, status


# ------------------------------------------------------------
# FUNCTION 3: Validate Marks
# ------------------------------------------------------------
def get_marks(subject):

    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))

            if 0 <= mark <= 100:
                return mark

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# ------------------------------------------------------------
# FUNCTION 4: Validate Attendance
# ------------------------------------------------------------
def get_attendance():

    while True:
        try:
            attendance = float(input("Enter Attendance Percentage: "))

            if 0 <= attendance <= 100:
                return attendance

            print("Attendance must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# ------------------------------------------------------------
# FUNCTION 5: Find Student
# ------------------------------------------------------------
def find_student(roll_no):

    if roll_no in students:
        return students[roll_no]

    print("Student not found!")
    return None


# ------------------------------------------------------------
# FUNCTION 6: Add Student
# ------------------------------------------------------------
def add_student():

    roll_no = input("\nEnter Student Roll Number: ").strip()

    if roll_no == "":
        print("Roll number cannot be empty!")
        return

    if roll_no in students:
        print("Duplicate Roll Number! Student already exists.")
        return

    name = input("Enter Student Name: ").strip()

    if not name or not any(char.isalpha() for char in name):
        print("Invalid student name!")
        return

    marks = []

    print("\nEnter Marks (0-100):")

    for subject in SUBJECTS:
        marks.append(get_marks(subject))

    attendance = get_attendance()

    students[roll_no] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("\nStudent added successfully!")


# ------------------------------------------------------------
# FUNCTION 7: Display Student Result
# ------------------------------------------------------------
def display_student():

    roll_no = input("\nEnter Roll Number: ").strip()

    student = find_student(roll_no)

    if student is None:
        return

    marks = student["marks"]

    total, average, highest, lowest, grade, status = calculate_result(marks)

    print("\n========== STUDENT RESULT ==========")

    print("Roll Number :", roll_no)
    print("Name        :", student["name"])

    print("\nSubject-wise Marks:")

    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {marks[i]}")

    print("------------------------------------")

    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)

    print("\nAcademic Result:", status)

    print("Attendance:", student["attendance"], "%")

    if student["attendance"] >= 75:
        print("Examination Eligibility: ELIGIBLE")
    else:
        print("Examination Eligibility: NOT ELIGIBLE")
        print("Reason: Attendance below 75%.")

    print("====================================")


# ------------------------------------------------------------
# FUNCTION 8: Display All Students
# ------------------------------------------------------------
def display_all_students():

    if not students:
        print("No student records available!")
        return

    print("\n================ ALL STUDENTS ================")

    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Grade':10}{'Result'}")

    print("-" * 70)

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])

        total, average, highest, lowest, grade, status = result

        print(
            f"{roll_no:12}"
            f"{student['name']:20}"
            f"{average:<12.2f}"
            f"{grade:10}"
            f"{status}"
        )

    print("=" * 70)


# ------------------------------------------------------------
# FUNCTION 9: Class Performance Analysis
# ------------------------------------------------------------
def class_analysis():

    if not students:
        print("No student records available!")
        return

    averages = []
    passed = 0
    failed = 0

    for student in students.values():

        result = calculate_result(student["marks"])

        averages.append(result[1])

        if result[5] == "PASS":
            passed += 1
        else:
            failed += 1

    total_students = len(students)

    class_average = sum(averages) / total_students

    pass_percentage = (passed / total_students) * 100

    print("\n========== CLASS PERFORMANCE ==========")

    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", max(averages))
    print("Lowest Average :", min(averages))
    print("Passed         :", passed)
    print("Failed         :", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 10: Find Class Topper
# ------------------------------------------------------------
def find_topper():

    if not students:
        print("No student records available!")
        return

    topper_roll = None
    topper_average = -1

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]

        if average > topper_average:
            topper_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    print("\n========== CLASS TOPPER ==========")

    print("Roll Number :", topper_roll)
    print("Name        :", topper["name"])
    print("Average     :", round(topper_average, 2))
    print("Grade       :", calculate_grade(topper_average))

    print("==================================")


# ------------------------------------------------------------
# FUNCTION 11: Delete Student
# ------------------------------------------------------------
def delete_student():

    roll_no = input("Enter Roll Number to delete: ").strip()

    if roll_no in students:

        del students[roll_no]

        print("Student deleted successfully!")

    else:
        print("Student not found!")


# ------------------------------------------------------------
# FUNCTION 12: Update Student Marks
# ------------------------------------------------------------
def update_marks():

    roll_no = input("Enter Roll Number: ").strip()

    student = find_student(roll_no)

    if student is None:
        return

    print("\nSelect Subject:")

    for i, subject in enumerate(SUBJECTS, 1):
        print(i, subject)

    try:
        choice = int(input("Enter Subject Number: "))

        if 1 <= choice <= len(SUBJECTS):

            index = choice - 1
            subject = SUBJECTS[index]

            student["marks"][index] = get_marks(subject)

            print("Marks updated successfully!")

            result = calculate_result(student["marks"])

            print("New Total:", result[0])
            print("New Average:", round(result[1], 2))
            print("New Grade:", result[4])
            print("New Result:", result[5])

        else:
            print("Invalid subject number!")

    except ValueError:
        print("Please enter a valid choice.")


# ------------------------------------------------------------
# FUNCTION 13: Student Ranking
# ------------------------------------------------------------
def student_ranking():

    if not students:
        print("No student records available!")
        return

    ranking = []

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])

        ranking.append((
            roll_no,
            student["name"],
            result[1],
            result[4]
        ))

    # Sort averages in descending order
    ranking.sort(key=lambda x: x[2], reverse=True)

    print("\n========== STUDENT RANKING ==========")

    print(f"{'Rank':8}{'Roll No':12}{'Name':20}{'Average':12}{'Grade'}")

    previous_average = None
    rank = 0

    for position, record in enumerate(ranking, 1):

        roll, name, average, grade = record

        # Competition ranking
        if average != previous_average:
            rank = position

        print(
            f"{rank:<8}"
            f"{roll:<12}"
            f"{name:<20}"
            f"{average:<12.2f}"
            f"{grade}"
        )

        previous_average = average

    print("=====================================")


# ------------------------------------------------------------
# FUNCTION 14: Subject-Wise Performance Analysis
# ------------------------------------------------------------
def subject_analysis():

    if not students:
        print("No student records available!")
        return

    print("\n========== SUBJECT ANALYSIS ==========")

    for index, subject in enumerate(SUBJECTS):

        marks = []

        for student in students.values():
            marks.append(student["marks"][index])

        highest = max(marks)
        lowest = min(marks)
        average = sum(marks) / len(marks)

        topper_names = []

        for roll, student in students.items():

            if student["marks"][index] == highest:
                topper_names.append(student["name"])

        passed = sum(mark >= PASS_MARK for mark in marks)
        failed = len(marks) - passed

        print("\nSubject:", subject)

        print("Class Average  :", round(average, 2))
        print("Highest Marks  :", highest)
        print("Lowest Marks   :", lowest)
        print("Topper         :", ", ".join(topper_names))
        print("Students Passed:", passed)
        print("Students Failed:", failed)

        print("--------------------------------------")

    print("======================================")


# ------------------------------------------------------------
# FUNCTION 15: Scholarship Eligibility
# ------------------------------------------------------------
def scholarship():

    if not students:
        print("No student records available!")
        return

    count = 0

    print("\n======= SCHOLARSHIP ELIGIBILITY =======")

    for roll_no, student in students.items():

        marks = student["marks"]

        result = calculate_result(marks)

        average = result[1]
        status = result[5]

        python_marks = marks[0]
        mathematics_marks = marks[1]

        if (
            average >= 85
            and python_marks >= 80
            and mathematics_marks >= 80
            and status == "PASS"
        ):

            count += 1

            print("\nRoll No:", roll_no)
            print("Name:", student["name"])
            print("Average:", round(average, 2))
            print("Status: Eligible")

    if count == 0:
        print("\nNo students are eligible for the scholarship.")

    print("\nTotal Eligible Students:", count)

    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 16: Re-Examination Management
# ------------------------------------------------------------
def re_examination():

    if not students:
        print("No student records available!")
        return

    failed_students = {}

    print("\n======= RE-EXAMINATION LIST =======")

    for roll_no, student in students.items():

        failed_subjects = {}

        for i, subject in enumerate(SUBJECTS):

            if student["marks"][i] < PASS_MARK:
                failed_subjects[i] = student["marks"][i]

        if failed_subjects:

            failed_students[roll_no] = failed_subjects

            print("\nRoll No:", roll_no)
            print("Name:", student["name"])

            for index, mark in failed_subjects.items():

                print("Failed Subject:", SUBJECTS[index])
                print("Previous Marks:", mark)

    if not failed_students:
        print("No students require re-examination.")
        return

    roll_no = input("\nEnter Student Roll Number: ").strip()

    if roll_no not in failed_students:
        print("Invalid roll number or student has not failed.")
        return

    student = students[roll_no]

    for index in failed_students[roll_no]:

        subject = SUBJECTS[index]

        print("\nEnter new marks for", subject)

        student["marks"][index] = get_marks(subject)

    result = calculate_result(student["marks"])

    print("\nMarks updated successfully!")

    print("New Total  :", result[0])
    print("New Average:", round(result[1], 2))
    print("New Grade  :", result[4])
    print("New Result :", result[5])

    print("===================================")


# ------------------------------------------------------------
# FUNCTION 17: Compare Two Students
# ------------------------------------------------------------
def compare_students():

    if len(students) < 2:
        print("At least two students are required.")
        return

    roll1 = input("Enter First Roll Number: ").strip()
    roll2 = input("Enter Second Roll Number: ").strip()

    if roll1 == roll2:
        print("Please enter two different roll numbers.")
        return

    s1 = find_student(roll1)

    if s1 is None:
        return

    s2 = find_student(roll2)

    if s2 is None:
        return

    print("\n======= STUDENT COMPARISON =======")

    print("Student 1:", s1["name"])
    print("Student 2:", s2["name"])

    print("\nSubject-wise Comparison:")

    print(f"{'Subject':20}{s1['name']:15}{s2['name']:15}Better Performer")

    for i, subject in enumerate(SUBJECTS):

        m1 = s1["marks"][i]
        m2 = s2["marks"][i]

        if m1 > m2:
            better = s1["name"]
        elif m2 > m1:
            better = s2["name"]
        else:
            better = "Tie"

        print(
            f"{subject:20}"
            f"{m1:<15}"
            f"{m2:<15}"
            f"{better}"
        )

    avg1 = calculate_result(s1["marks"])[1]
    avg2 = calculate_result(s2["marks"])[1]

    print("\n", s1["name"], "Average:", round(avg1, 2))
    print(s2["name"], "Average:", round(avg2, 2))

    if avg1 > avg2:
        print("Overall Result:", s1["name"], "performed better.")
    elif avg2 > avg1:
        print("Overall Result:", s2["name"], "performed better.")
    else:
        print("Overall Result: Both students have equal averages.")

    print("==================================")


# ------------------------------------------------------------
# FUNCTION 18: Attendance Management
# ------------------------------------------------------------
def attendance_management():

    if not students:
        print("No student records available!")
        return

    roll_no = input("Enter Roll Number: ").strip()

    student = find_student(roll_no)

    if student is None:
        return

    print("Current Attendance:", student["attendance"], "%")

    student["attendance"] = get_attendance()

    print("Attendance updated successfully!")

    if student["attendance"] >= 75:
        print("Examination Eligibility: ELIGIBLE")
    else:
        print("Examination Eligibility: NOT ELIGIBLE")


# ------------------------------------------------------------
# FUNCTION 19: Export Results to CSV
# ------------------------------------------------------------
def export_csv():

    if not students:
        print("No student records available to export!")
        return

    with open("student_results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Roll Number",
            "Student Name",
            "Python Marks",
            "Mathematics Marks",
            "English Marks",
            "Physics Marks",
            "Data Analytics Marks",
            "Total Marks",
            "Average",
            "Grade",
            "Result"
        ])

        for roll_no, student in students.items():

            result = calculate_result(student["marks"])

            writer.writerow([
                roll_no,
                student["name"],
                *student["marks"],
                result[0],
                round(result[1], 2),
                result[4],
                result[5]
            ])

    print("CSV file exported successfully!")

    try:
        from google.colab import files
        files.download("student_results.csv")

    except ImportError:
        print("File saved as student_results.csv in your project folder.")


# ------------------------------------------------------------
# MAIN PROGRAM: 15-OPTION MENU
# ------------------------------------------------------------
def main():

    while True:

        print("""
=========================================
       ADVANCED STUDENT MANAGEMENT
=========================================

1. Add Student
2. Display Student Result
3. Display All Students
4. Class Performance Analysis
5. Find Class Topper
6. Delete Student
7. Update Student Marks
8. Student Ranking
9. Subject-Wise Analysis
10. Scholarship Eligibility
11. Re-Examination Management
12. Compare Two Students
13. Attendance Management
14. Export Results to CSV
15. Exit

=========================================
""")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_student()

        elif choice == "3":
            display_all_students()

        elif choice == "4":
            class_analysis()

        elif choice == "5":
            find_topper()

        elif choice == "6":
            delete_student()

        elif choice == "7":
            update_marks()

        elif choice == "8":
            student_ranking()

        elif choice == "9":
            subject_analysis()

        elif choice == "10":
            scholarship()

        elif choice == "11":
            re_examination()

        elif choice == "12":
            compare_students()

        elif choice == "13":
            attendance_management()

        elif choice == "14":
            export_csv()

        elif choice == "15":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 15.")


# Start Application
main()