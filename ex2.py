from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

class Student(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., gt=0)

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

def find_student(student_id):
    for s in students:
        if s["id"] == student_id:
            return s
    return None

@app.post("/students")
def add_student(student: Student):
    for s in students:
        if s["code"] == student.code:
            raise HTTPException(400, "Code bị trùng")

    new_student = student.dict()
    new_student["id"] = len(students) + 1
    students.append(new_student)
    return new_student

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    student = find_student(student_id)
    if not student:
        raise HTTPException(404, "Student not found")
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, new_data: Student):
    student = find_student(student_id)
    if not student:
        raise HTTPException(404, "Student not found")

    for s in students:
        if s["code"] == new_data.code and s["id"] != student_id:
            raise HTTPException(400, "Code bị trùng")

    student.update(new_data.dict())
    return student

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    student = find_student(student_id)
    if not student:
        raise HTTPException(404, "Student not found")

    students.remove(student)
    return {"message": "Đã xóa"}