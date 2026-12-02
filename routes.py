from processing_service import run_processing
from flask import Blueprint, request, jsonify
from services import StudentService

student_bp = Blueprint("students", __name__)
student_service = StudentService()


@student_bp.route("/students", methods=["GET"])
def get_students():
    return jsonify(student_service.get_all_students()), 200


@student_bp.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or "name" not in data or "mark" not in data:
        return jsonify({"error": "Name and mark are required"}), 400

    try:
        student = student_service.add_student(data["name"], data["mark"])
        return jsonify(student), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@student_bp.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or "name" not in data or "mark" not in data:
        return jsonify({"error": "Name and mark are required"}), 400

    try:
        student = student_service.update_student(
            student_id, data["name"], data["mark"]
        )
        return jsonify(student), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except LookupError as error:
        return jsonify({"error": str(error)}), 404


@student_bp.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        student_service.delete_student(student_id)
        return jsonify({"message": "Student deleted"}), 200
    except LookupError as error:
        return jsonify({"error": str(error)}), 404
@student_bp.route("/students/summary", methods=["GET"])
def student_summary():
    students = student_service.get_all_students()

    total_students = len(students)
    average_mark = (
        sum(student["mark"] for student in students) / total_students
        if total_students else 0
    )

    return jsonify({
        "total_students": total_students,
        "average_mark": round(average_mark, 2)
    }), 200
@student_bp.route("/process", methods=["GET"])
def process_backend():
    mode = request.args.get("mode", "sequential")

    try:
        result = run_processing(mode)
        return jsonify(result), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400