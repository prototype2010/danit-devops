import json
import os

import requests

BASE_URL = "http://127.0.0.1:5000/students"
RESULTS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.txt")

lines = []


def log(text=""):
    print(text)
    lines.append(text)


def step(number, title, method, url, body=None):
    response = requests.request(method, url, json=body)
    log(f"{number}. {title}")
    log(f"{method} {url}")
    if body is not None:
        log(f"Body: {json.dumps(body)}")
    log(f"Status: {response.status_code}")
    log(json.dumps(response.json(), indent=2))
    log("-" * 60)
    return response.json()


def main():
    step(1, "Get all students", "GET", BASE_URL)

    new_students = [
        {"first_name": "John", "last_name": "Smith", "age": 20},
        {"first_name": "Emily", "last_name": "Johnson", "age": 22},
        {"first_name": "Michael", "last_name": "Brown", "age": 25},
    ]
    ids = []
    for i, student in enumerate(new_students, start=1):
        created = step(f"2.{i}", f"Create student #{i}", "POST", BASE_URL, student)
        ids.append(created["id"])
    first_id, second_id, third_id = ids

    step(3, "Get information about all students", "GET", BASE_URL)

    step(4, "Update the age of the second student", "PATCH", f"{BASE_URL}/{second_id}", {"age": 23})
    step(5, "Get information about the second student", "GET", f"{BASE_URL}/{second_id}")

    step(
        6,
        "Update first name, last name and age of the third student",
        "PUT",
        f"{BASE_URL}/{third_id}",
        {"first_name": "Sarah", "last_name": "Davis", "age": 21},
    )
    step(7, "Get information about the third student", "GET", f"{BASE_URL}/{third_id}")

    step(8, "Get all students", "GET", BASE_URL)

    step(9, "Delete the first student", "DELETE", f"{BASE_URL}/{first_id}")

    step(10, "Get all students", "GET", BASE_URL)

    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Results saved to {RESULTS_FILE}")


if __name__ == "__main__":
    main()
