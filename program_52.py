
import csv
import json

raw_data = """Name,Age,Salary,Join Date
Alice, 30, 95000, 2015-03-01
Bob, , 60000, 2018-07-15
Charlie, 35, Unknown, 2024-02-01
Diana, 40, 110000, 2021-11-03"""

lines = raw_data.splitlines()
reader = csv.DictReader(lines)

cleaned_records = []

for row in reader:
    row = {key: value.strip() for key, value in row.items()}

    try:
        if not row["Age"] or not row["Salary"]:
            continue

        if row["Salary"].lower() == "unknown":
            continue

        age = int(row["Age"])
        salary = float(row["Salary"])

        record = {
            "name": row["Name"],
            "age": age,
            "salary": salary,
            "join_date": row["Join Date"]
        }

        cleaned_records.append(record)

    except ValueError:
        continue

with open("cleaned_data.json", "w") as file:
    json.dump(cleaned_records, file, indent=2)

print("Cleaned records:")
print(json.dumps(cleaned_records, indent=2))
print("JSON file created successfully.")
