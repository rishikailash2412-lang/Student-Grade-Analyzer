
def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return calculate_total(marks) / len(marks)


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


def check_result(marks):
    if all(mark >= 35 for mark in marks):
        return "PASS"
    else:
        return "FAIL"


def main():
    print("===== STUDENT GRADE ANALYZER =====")

    student_name = input("Enter student name: ").strip()

    while not student_name:
        student_name = input("Enter a valid name: ").strip()

    subjects = [
        "Python",
        "Java",
        "Maths",
        "English",
        "Computer Science"
    ]

    marks = []

    for subject in subjects:
        while True:
            try:
                mark = int(input("Enter marks for " + subject + ": "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Enter marks between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)
    result = check_result(marks)

    student = {
        "name": student_name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "result": result
    }

    print("\n===== STUDENT PERFORMANCE REPORT =====")

    print("Student Name:", student["name"])

    for i in range(len(subjects)):
        print(subjects[i], ":", student["marks"][i])

    print("--------------------------------------")
    print("Total Marks:", student["total"], "/ 500")
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])
    print("Result:", student["result"])

    print("======================================")


main()
