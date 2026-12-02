
from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return "Student Management System"

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data or "name" not in data or "mark" not in data:
        return jsonify({"error": "Name and mark are required"}), 400

    if not isinstance(data["mark"], (int, float)) or isinstance(data["mark"], bool) or data["mark"] < 0 or data["mark"] > 100:
        return jsonify({"error": "Mark must be between 0 and 100"}), 400

    student = {
        "id": len(students) + 1,
        "name": data["name"],
        "mark": data["mark"]
    }

    students.append(student)
    return jsonify(student), 201

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    for student in students:
        if student["id"] == student_id:
            if not data or "name" not in data or "mark" not in data:
                return jsonify({"error": "Name and mark are required"}), 400

            if not isinstance(data["mark"], (int, float)) or isinstance(data["mark"], bool) or data["mark"] < 0 or data["mark"] > 100:
                return jsonify({"error": "Mark must be between 0 and 100"}), 400

            student["name"] = data["name"]
            student["mark"] = data["mark"]
            return jsonify(student), 200

    return jsonify({"error": "Student not found"}), 404

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return jsonify({"message": "Student deleted"}), 200

    return jsonify({"error": "Student not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
