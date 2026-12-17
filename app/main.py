
from fastapi import FastAPI
from app.schemas import ToolRequest
from app.data_store import load_json
from app.authorization import get_accessible_student_ids
from app.responses import success, failure

app = FastAPI(
    title="Alcovia Assistant Tool Layer",
    description="Backend tools for the Alcovia AI Assistant",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Alcovia Tool Layer is running"}


@app.post("/tools/list_students")
def list_students(request: ToolRequest):
    if request.role not in ["teen", "parent", "coach"]:
        return failure("invalid_request", "Invalid role")

    accessible_ids = get_accessible_student_ids(
        request.caller_id,
        request.role
    )

    if not accessible_ids:
        return failure("forbidden", "Caller has no accessible students")

    students = load_json("students.json")
    name = request.args.get("name")

    results = [
        {
            "student_id": student["student_id"],
            "name": student["name"],
            "grade": student["grade"],
            "coach_id": student["coach_id"],
            "status": student["status"]
        }
        for student in students
        if student["student_id"] in accessible_ids
        and (
            not name
            or name.lower() in student["name"].lower()
        )
    ]

    return success({"students": results})

@app.post("/tools/get_roadmap")
def get_roadmap(request: ToolRequest):
    if request.role not in ["teen", "parent", "coach"]:
        return failure("invalid_request", "Invalid role")

    student_id = request.args.get("student_id")

    if not student_id:
        return failure("invalid_request", "student_id is required")

    students = load_json("students.json")

    student = next(
        (s for s in students if s["student_id"] == student_id),
        None
    )

    if student is None:
        return failure("not_found", "Student not found")

    accessible_ids = get_accessible_student_ids(
        request.caller_id,
        request.role
    )

    if student_id not in accessible_ids:
        return failure("forbidden", "Access denied")

    roadmaps = load_json("roadmaps.json")

    roadmap = next(
        (r for r in roadmaps if r["student_id"] == student_id),
        None
    )

    if roadmap is None:
        return failure("not_found", "Roadmap not found")

    return success(roadmap)
