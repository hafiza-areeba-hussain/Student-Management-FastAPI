from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel


app = FastAPI(title="Student Management System")


students = ["Areeba","Ayesha","Amna","Asma"]

class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# 1.POST
@app.post("/students/")
def add_student(student: Student):

    new_student = student.model_dump()
    new_student["id"] = len(students) + 1

    students.append(new_student)

    return {
        "message": "Student added successfully",
        "student": new_student
    }


# 2.GET
@app.get("/students/")
def get_students():

    return {
        "total_students": len(students),
        "students": students
    }


# GET - Search student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 3. PUT
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_data: Student):

    for student in students:
        if student["id"] == student_id:

            student.update(updated_data.model_dump())

            return {
                "message": "Student updated successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 4. DELETE 
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
