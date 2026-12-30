
students = []

n = int(input("Enter number of students: "))

for i in range(n):
    roll = input("Enter roll number: ")
    name = input("Enter name: ")

    marks = tuple(
        float(input(f"Enter subject {j+1} marks: "))
        for j in range(4)
    )

    students.append((roll, name, marks))

results = []
subject_total = [0] * 4
passed = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((name, percentage, grade, total))

    for i, mark in enumerate(marks):
        subject_total[i] += mark

    if all(mark >= 40 for mark in marks):
        passed += 1

    print(roll, name, total, percentage, grade)

if results:
    print("\nTopper:", max(results, key=lambda x: x[1]))
    print("Lowest:", min(results, key=lambda x: x[1]))

    print("Subject Averages:",
          tuple(round(x/n, 2) for x in subject_total))

    print("Students Passed:", passed)

    ranked = tuple(
        x[0] for x in sorted(
            results, key=lambda x: x[1], reverse=True
        )
    )

    print("Ranked Students:", ranked)
