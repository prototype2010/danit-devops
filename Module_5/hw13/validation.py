from flask import jsonify, request

EDITABLE_FIELDS = {"first_name", "last_name", "age"}


def error(message, status):
    return jsonify({"error": message}), status


def validate_body(required_fields):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return None, error("Request body is empty or is not a JSON object", 400)

    unknown = set(data) - required_fields
    if unknown:
        return None, error(f"Unknown fields: {', '.join(sorted(unknown))}", 400)

    missing = required_fields - set(data)
    if missing:
        return None, error(f"Missing required fields: {', '.join(sorted(missing))}", 400)

    for field in ("first_name", "last_name"):
        if field in data and (not isinstance(data[field], str) or not data[field].strip()):
            return None, error(f"Field '{field}' must be a non-empty string", 400)
        if field in data:
            data[field] = data[field].strip()

    if "age" in data:
        age = data["age"]
        if isinstance(age, bool) or not isinstance(age, int) or age <= 0:
            return None, error("Field 'age' must be a positive integer", 400)

    return data, None
