from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Student, Subject, Grade
from schemas import StudentCreate, SubjectCreate, GradeCreate

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Hello Yeye!"}


# ======== STUDENTS ========
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    return student


@app.post("/students")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    new_student = Student(
        name=student.name,
        age=student.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    existing_student.name = student.name
    existing_student.age = student.age

    db.commit()
    db.refresh(existing_student)

    return existing_student


@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}


# ======== SUBJECTS ========
@app.get("/subjects")
def get_subjects(db: Session = Depends(get_db)):
    subjects = db.query(Subject).all()
    return subjects


@app.get("/subjects/{subject_id}")
def get_subject(subject_id: int, db: Session = Depends(get_db)):
    subject = db.query(Subject).filter(
        Subject.id == subject_id
    ).first()

    return subject


@app.post("/subjects")
def create_subject(
    subject: SubjectCreate,
    db: Session = Depends(get_db)
):
    new_subject = Subject(
        subject_name=subject.subject_name
    )

    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)

    return new_subject


@app.put("/subjects/{subject_id}")
def update_subject(
    subject_id: int,
    subject: SubjectCreate,
    db: Session = Depends(get_db)
):
    existing_subject = db.query(Subject).filter(
        Subject.id == subject_id
    ).first()

    existing_subject.subject_name = subject.subject_name

    db.commit()
    db.refresh(existing_subject)

    return existing_subject


@app.delete("/subjects/{subject_id}")
def delete_subject(
    subject_id: int,
    db: Session = Depends(get_db)
):
    subject = db.query(Subject).filter(
        Subject.id == subject_id
    ).first()

    db.delete(subject)
    db.commit()

    return {"message": "Subject deleted successfully"}


# ======== GRADES ========
@app.get("/grades")
def get_grades(
    db: Session = Depends(get_db)
):
    grades = db.query(Grade).all()

    result = []

    for grade in grades:
        result.append({
            "student": grade.student.name,
            "subject": grade.subject.subject_name,
            "grade": float(grade.grade)
        })

    return result


@app.get("/grades/{grade_id}")
def get_grade(grade_id: int, db: Session = Depends(get_db)):
    grade = db.query(Grade).filter(
        Grade.id == grade_id
    ).first()

    if not grade:
        return {"message": "Grade not found"}

    return {
        "student": grade.student.name,
        "subject": grade.subject.subject_name,
        "grade": float(grade.grade)
    }


@app.post("/grades")
def create_grade(
    grade: GradeCreate,
    db: Session = Depends(get_db)
):
    new_grade = Grade(
        student_id=grade.student_id,
        subject_id=grade.subject_id,
        grade=grade.grade
    )

    db.add(new_grade)
    db.commit()
    db.refresh(new_grade)

    return new_grade


@app.put("/grades/{grade_id}")
def update_grade(
    grade_id: int,
    grade: GradeCreate,
    db: Session = Depends(get_db)
):
    existing_grade = db.query(Grade).filter(
        Grade.id == grade_id
    ).first()

    existing_grade.student_id = grade.student_id
    existing_grade.subject_id = grade.subject_id
    existing_grade.grade = grade.grade

    db.commit()
    db.refresh(existing_grade)

    return existing_grade


@app.delete("/grades/{grade_id}")
def delete_grade(
    grade_id: int,
    db: Session = Depends(get_db)
):
    grade = db.query(Grade).filter(
        Grade.id == grade_id
    ).first()

    db.delete(grade)
    db.commit()

    return {"message": "Grade deleted successfully"}


# ======== REPORTS ========
@app.get("/students/{student_id}/average")
def get_average_grade(
    student_id: int,
    db: Session = Depends(get_db)
):
    grades = db.query(Grade).filter(
        Grade.student_id == student_id
    ).all()

    if len(grades) == 0:
        return {"message": "No grades found for this student"}

    total = 0

    for grade in grades:
        total += float(grade.grade)

    average = total / len(grades)

    return {
        "student": grades[0].student.name,
        "average_grade": average
    }
