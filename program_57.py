
from collections import Counter
from functools import reduce
from datetime import date
import random

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

averages = {}

for name, marks in students.items():
    averages[name] = sum(marks) / len(marks)
    print(name, "Average:", round(averages[name], 2))

highest = max(averages, key=averages.get)
print("Highest Average:", highest, averages[highest])

selected = random.choice(list(students.keys()))
print("Randomly Selected Student:", selected)

print("Current Date:", date.today())

grades = []

for average in averages.values():
    if average >= 90:
        grades.append("A")
    elif average >= 80:
        grades.append("B")
    elif average >= 70:
        grades.append("C")
    else:
        grades.append("D")

print("Grade Classification:", Counter(grades))

total_marks = reduce(
    lambda x, y: x + y,
    [mark for marks in students.values() for mark in marks]
)

print("Total Marks:", total_marks)
