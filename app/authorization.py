
from app.data_store import load_json


def get_accessible_student_ids(caller_id: str, role: str) -> list:
    if role == "teen":
        students = load_json("students.json")
        return [
            s["student_id"]
            for s in students
            if s["student_id"] == caller_id
        ]

    if role == "parent":
        parents = load_json("parents.json")
        parent = next(
            (p for p in parents if p["parent_id"] == caller_id),
            None
        )
        return parent["student_ids"] if parent else []

    if role == "coach":
        coaches = load_json("coaches.json")
        coach = next(
            (c for c in coaches if c["coach_id"] == caller_id),
            None
        )
        return coach["student_ids"] if coach else []

    return []


def can_access_student(caller_id: str, role: str, student_id: str) -> bool:
    return student_id in get_accessible_student_ids(caller_id, role)
