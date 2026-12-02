
import sys
import random
import itertools
from collections import defaultdict
from functools import reduce
from datetime import date
import math

students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 80),
    ("Arjun", "AI", 88),
    ("Meena", "AI", 90),
    ("Ravi", "AI", 76),
    ("Sneha", "AI", 84),
    ("Asha", "Data Science", 91),
    ("Vikram", "Data Science", 82),
    ("Neha", "Data Science", 87),
    ("Manoj", "Cyber Security", 79)
]

if len(sys.argv) < 2:
    print("Usage: python Program_58.py 3")
    sys.exit()

team_size = int(sys.argv[1])

if team_size <= 0:
    print("Team size must be positive.")
    sys.exit()

departments = defaultdict(list)

for student in students:
    departments[student[1]].append(student)

print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)
print("Allocation Date:", date.today().strftime("%d-%m-%Y"))

for department, members in departments.items():
    possible_teams = list(itertools.combinations(members, team_size))

    if not possible_teams:
        print("\nDepartment:", department)
        print("Not enough students to form a team.")
        continue

    selected_team = random.choice(possible_teams)

    total = reduce(lambda x, y: x + y[2], selected_team, 0)
    average = total / len(selected_team)

    print("\nDepartment:", department)
    print("Selected Team:")

    for i, student in enumerate(selected_team, 1):
        print(i, student[0], "-", student[2])

    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
