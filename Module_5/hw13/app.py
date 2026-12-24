from flask import Flask, jsonify, request

from storage import find_student, read_students, write_students
from validation import EDITABLE_FIELDS, error, validate_body

app = Flask(__name__)


@app.get("/students")
def get_students():
    students = read_students()
    last_name = request.args.get("last_name")
    if last_name is None:
        return jsonify(students)

    found = [s for s in students if s["last_name"].lower() == last_name.lower()]
    if not found:
        return error(f"No students found with last name '{last_name}'", 404)
    return jsonify(found)


@app.get("/students/<int:student_id>")
def get_student(student_id):
    student = find_student(read_students(), student_id)
    if student is None:
        return error(f"Student with id {student_id} not found", 404)
    return jsonify(student)


@app.post("/students")
def create_student():
    data, err = validate_body(EDITABLE_FIELDS)
    if err:
        return err

    students = read_students()
    new_id = max((s["id"] for s in students), default=0) + 1
    student = {"id": new_id, **{f: data[f] for f in ("first_name", "last_name", "age")}}
    students.append(student)
    write_students(students)
    return jsonify(student), 201


@app.put("/students/<int:student_id>")
def update_student(student_id):
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        return error(f"Student with id {student_id} not found", 404)

    data, err = validate_body(EDITABLE_FIELDS)
    if err:
        return err

    student.update(data)
    write_students(students)
    return jsonify(student)


@app.patch("/students/<int:student_id>")
def update_student_age(student_id):
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        return error(f"Student with id {student_id} not found", 404)

    data, err = validate_body({"age"})
    if err:
        return err

    student["age"] = data["age"]
    write_students(students)
    return jsonify(student)


@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        return error(f"Student with id {student_id} not found", 404)

    students.remove(student)
    write_students(students)
    return jsonify({"message": f"Student with id {student_id} deleted successfully"})


if __name__ == "__main__":
    app.run(debug=True)
