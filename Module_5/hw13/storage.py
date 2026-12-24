import csv
import os

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")
FIELDNAMES = ["id", "first_name", "last_name", "age"]


def read_students():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        return [
            {
                "id": int(row["id"]),
                "first_name": row["first_name"],
                "last_name": row["last_name"],
                "age": int(row["age"]),
            }
            for row in csv.DictReader(f)
        ]


def write_students(students):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(students)


def find_student(students, student_id):
    return next((s for s in students if s["id"] == student_id), None)
