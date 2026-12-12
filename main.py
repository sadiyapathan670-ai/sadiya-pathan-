def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


name = input("Enter your name: ")

subjects = ["Maths", "Physics", "Python",
            "Electronics", "English"]

marks = []

for subject in subjects:
    mark = float(input("Enter " + subject + " marks: "))
    marks.append(mark)

total = sum(marks)
percentage = total / 5

print("Student:", name)
print("Total:", total, "/ 500")
print("Percentage:", percentage)
print("Grade:", calculate_grade(percentage))
if all(mark >= 35 for mark in marks):
    print("Result: PASS")
else:
    print("Result: FAIL")
