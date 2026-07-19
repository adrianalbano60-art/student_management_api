from pydantic import BaseModel


class StudentCreate(BaseModel):
    name: str
    age: int


class SubjectCreate(BaseModel):
    subject_name: str


class GradeCreate(BaseModel):
    student_id: int
    subject_id: int
    grade: float
