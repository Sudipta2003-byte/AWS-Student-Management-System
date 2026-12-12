
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import database


# Create FastAPI application only once
app = FastAPI(
    title="Student Management API",
    description="REST API for managing student records",
    version="1.0.0"
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


database.create_table()


# Student model
class Student(BaseModel):
    student_id: str = Field(min_length=1, max_length=30)
    name: str = Field(min_length=1, max_length=100)
    course: str = Field(min_length=1, max_length=100)


# Update model
class StudentUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    course: str = Field(min_length=1, max_length=100)


@app.get("/")
def home():
    return {"message": "Student Management API is running"}


@app.post("/students", status_code=201)
def add_student(student: Student):
    try:
        database.add_student(
            student.student_id,
            student.name,
            student.course
        )
        return {"message": "Student added successfully"}

    except Exception as error:
        raise HTTPException(
            status_code=409,
            detail="Unable to add student. Check whether the ID already exists."
        )


@app.get("/students")
def get_students():
    return {"students": database.view_students()}


@app.get("/students/{student_id}")
def get_student(student_id: str):
    student = database.search_student(student_id)

    if not student:
        raise HTTPException(404, "Student not found")

    return {
        "student_id": student[0],
        "name": student[1],
        "course": student[2]
    }


@app.put("/students/{student_id}")
def update_student(student_id: str, student: StudentUpdate):
    result = database.update_student(
        student_id,
        student.name,
        student.course
    )

    if not result:
        raise HTTPException(404, "Student not found")

    return {"message": "Student updated successfully"}


@app.delete("/students/{student_id}")
def delete_student(student_id: str):
    result = database.delete_student(student_id)

    if not result:
        raise HTTPException(404, "Student not found")

    return {"message": "Student deleted successfully"}
