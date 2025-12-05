from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_holidays_id(db: Session, id: int):

    query = db.query(models.Holidays)
    query = query.filter(and_(models.Holidays.id == id))

    holidays_one = query.first()

    holidays_one = (
        (
            holidays_one.to_dict()
            if hasattr(holidays_one, "to_dict")
            else vars(holidays_one)
        )
        if holidays_one
        else holidays_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holidays_one": holidays_one},
    }
    return res


async def get_holidays(db: Session):

    query = db.query(models.Holidays)

    holidays_all = query.all()
    holidays_all = (
        [new_data.to_dict() for new_data in holidays_all]
        if holidays_all
        else holidays_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holidays_all": holidays_all},
    }
    return res


async def get_teacher_course_assignments_id(db: Session, id: int):

    query = db.query(models.TeacherCourseAssignments)
    query = query.filter(and_(models.TeacherCourseAssignments.id == id))

    teacher_course_assignments_one = query.first()

    teacher_course_assignments_one = (
        (
            teacher_course_assignments_one.to_dict()
            if hasattr(teacher_course_assignments_one, "to_dict")
            else vars(teacher_course_assignments_one)
        )
        if teacher_course_assignments_one
        else teacher_course_assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teacher_course_assignments_one": teacher_course_assignments_one},
    }
    return res


async def get_class_sections_id(db: Session, id: int):

    query = db.query(models.ClassSections)
    query = query.filter(and_(models.ClassSections.id == id))

    class_sections_one = query.first()

    class_sections_one = (
        (
            class_sections_one.to_dict()
            if hasattr(class_sections_one, "to_dict")
            else vars(class_sections_one)
        )
        if class_sections_one
        else class_sections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_one": class_sections_one},
    }
    return res


async def get_teachers_id(db: Session, id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))

    teachers_one = query.first()

    teachers_one = (
        (
            teachers_one.to_dict()
            if hasattr(teachers_one, "to_dict")
            else vars(teachers_one)
        )
        if teachers_one
        else teachers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_one": teachers_one},
    }
    return res


async def post_teachers(db: Session, raw_data: schemas.PostTeachers):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    department: str = raw_data.department
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "user_id": user_id,
        "created_at": created_at,
        "department": department,
    }
    new_teachers = models.Teachers(**record_to_be_added)
    db.add(new_teachers)
    db.commit()
    db.refresh(new_teachers)
    teachers_inserted_record = new_teachers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_inserted_record": teachers_inserted_record},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    course_code: str = raw_data.course_code
    course_name: str = raw_data.course_name
    department: str = raw_data.department
    semester: int = raw_data.semester
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "semester": semester,
        "is_active": is_active,
        "created_at": created_at,
        "department": department,
        "course_code": course_code,
        "course_name": course_name,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    user_id: int = raw_data.user_id
    section_id: int = raw_data.section_id
    name: str = raw_data.name
    roll_number: str = raw_data.roll_number
    department: str = raw_data.department
    semester: int = raw_data.semester
    status: str = raw_data.status

    record_to_be_added = {
        "name": name,
        "status": status,
        "user_id": user_id,
        "semester": semester,
        "department": department,
        "section_id": section_id,
        "roll_number": roll_number,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    section_id: int = raw_data.section_id
    name: str = raw_data.name
    roll_number: str = raw_data.roll_number
    department: str = raw_data.department
    semester: int = raw_data.semester
    status: str = raw_data.status

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "user_id": user_id,
            "semester": semester,
            "department": department,
            "section_id": section_id,
            "roll_number": roll_number,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    attendance_records_one = query.first()

    attendance_records_one = (
        (
            attendance_records_one.to_dict()
            if hasattr(attendance_records_one, "to_dict")
            else vars(attendance_records_one)
        )
        if attendance_records_one
        else attendance_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_one": attendance_records_one},
    }
    return res


async def post_class_sections(db: Session, raw_data: schemas.PostClassSections):
    section_name: str = raw_data.section_name
    department: str = raw_data.department
    semester: int = raw_data.semester
    academic_year: str = raw_data.academic_year
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "semester": semester,
        "created_at": created_at,
        "department": department,
        "section_name": section_name,
        "academic_year": academic_year,
    }
    new_class_sections = models.ClassSections(**record_to_be_added)
    db.add(new_class_sections)
    db.commit()
    db.refresh(new_class_sections)
    class_sections_inserted_record = new_class_sections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_inserted_record": class_sections_inserted_record},
    }
    return res


async def put_class_sections_id(db: Session, raw_data: schemas.PutClassSectionsId):
    id: int = raw_data.id
    section_name: str = raw_data.section_name
    department: str = raw_data.department
    semester: int = raw_data.semester
    academic_year: str = raw_data.academic_year
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ClassSections)
    query = query.filter(and_(models.ClassSections.id == id))
    class_sections_edited_record = query.first()

    if class_sections_edited_record:
        for key, value in {
            "id": id,
            "semester": semester,
            "created_at": created_at,
            "department": department,
            "section_name": section_name,
            "academic_year": academic_year,
        }.items():
            setattr(class_sections_edited_record, key, value)

        db.commit()
        db.refresh(class_sections_edited_record)

        class_sections_edited_record = (
            class_sections_edited_record.to_dict()
            if hasattr(class_sections_edited_record, "to_dict")
            else vars(class_sections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_edited_record": class_sections_edited_record},
    }
    return res


async def delete_class_sections_id(db: Session, id: int):

    query = db.query(models.ClassSections)
    query = query.filter(and_(models.ClassSections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        class_sections_deleted = record_to_delete.to_dict()
    else:
        class_sections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_deleted": class_sections_deleted},
    }
    return res


async def post_teacher_course_assignments(
    db: Session, raw_data: schemas.PostTeacherCourseAssignments
):
    teacher_id: int = raw_data.teacher_id
    course_id: int = raw_data.course_id
    section_id: int = raw_data.section_id
    academic_year: str = raw_data.academic_year
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "course_id": course_id,
        "is_active": is_active,
        "created_at": created_at,
        "section_id": section_id,
        "teacher_id": teacher_id,
        "academic_year": academic_year,
    }
    new_teacher_course_assignments = models.TeacherCourseAssignments(
        **record_to_be_added
    )
    db.add(new_teacher_course_assignments)
    db.commit()
    db.refresh(new_teacher_course_assignments)
    teacher_course_assignments_inserted_record = (
        new_teacher_course_assignments.to_dict()
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "teacher_course_assignments_inserted_record": teacher_course_assignments_inserted_record
        },
    }
    return res


async def put_teacher_course_assignments_id(
    db: Session, raw_data: schemas.PutTeacherCourseAssignmentsId
):
    id: int = raw_data.id
    teacher_id: int = raw_data.teacher_id
    course_id: int = raw_data.course_id
    section_id: int = raw_data.section_id
    academic_year: str = raw_data.academic_year
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TeacherCourseAssignments)
    query = query.filter(and_(models.TeacherCourseAssignments.id == id))
    teacher_course_assignments_edited_record = query.first()

    if teacher_course_assignments_edited_record:
        for key, value in {
            "id": id,
            "course_id": course_id,
            "is_active": is_active,
            "created_at": created_at,
            "section_id": section_id,
            "teacher_id": teacher_id,
            "academic_year": academic_year,
        }.items():
            setattr(teacher_course_assignments_edited_record, key, value)

        db.commit()
        db.refresh(teacher_course_assignments_edited_record)

        teacher_course_assignments_edited_record = (
            teacher_course_assignments_edited_record.to_dict()
            if hasattr(teacher_course_assignments_edited_record, "to_dict")
            else vars(teacher_course_assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "teacher_course_assignments_edited_record": teacher_course_assignments_edited_record
        },
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def put_holidays_id(db: Session, raw_data: schemas.PutHolidaysId):
    id: int = raw_data.id
    date: datetime.date = convert_to_datetime(raw_data.date)
    reason: str = raw_data.reason
    is_mandatory: int = raw_data.is_mandatory
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Holidays)
    query = query.filter(and_(models.Holidays.id == id))
    holidays_edited_record = query.first()

    if holidays_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "reason": reason,
            "created_at": created_at,
            "is_mandatory": is_mandatory,
        }.items():
            setattr(holidays_edited_record, key, value)

        db.commit()
        db.refresh(holidays_edited_record)

        holidays_edited_record = (
            holidays_edited_record.to_dict()
            if hasattr(holidays_edited_record, "to_dict")
            else vars(holidays_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holidays_edited_record": holidays_edited_record},
    }
    return res


async def delete_holidays_id(db: Session, id: int):

    query = db.query(models.Holidays)
    query = query.filter(and_(models.Holidays.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        holidays_deleted = record_to_delete.to_dict()
    else:
        holidays_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holidays_deleted": holidays_deleted},
    }
    return res


async def get_teacher_course_assignments(db: Session):

    query = db.query(models.TeacherCourseAssignments)

    teacher_course_assignments_all = query.all()
    teacher_course_assignments_all = (
        [new_data.to_dict() for new_data in teacher_course_assignments_all]
        if teacher_course_assignments_all
        else teacher_course_assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teacher_course_assignments_all": teacher_course_assignments_all},
    }
    return res


async def post_holidays(db: Session, raw_data: schemas.PostHolidays):
    date: datetime.date = convert_to_datetime(raw_data.date)
    reason: str = raw_data.reason
    is_mandatory: int = raw_data.is_mandatory
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "date": date,
        "reason": reason,
        "created_at": created_at,
        "is_mandatory": is_mandatory,
    }
    new_holidays = models.Holidays(**record_to_be_added)
    db.add(new_holidays)
    db.commit()
    db.refresh(new_holidays)
    holidays_inserted_record = new_holidays.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holidays_inserted_record": holidays_inserted_record},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    course_code: str = raw_data.course_code
    course_name: str = raw_data.course_name
    department: str = raw_data.department
    semester: int = raw_data.semester
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "semester": semester,
            "is_active": is_active,
            "created_at": created_at,
            "department": department,
            "course_code": course_code,
            "course_name": course_name,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_attendance_records(db: Session):

    query = db.query(models.AttendanceRecords)

    attendance_records_all = query.all()
    attendance_records_all = (
        [new_data.to_dict() for new_data in attendance_records_all]
        if attendance_records_all
        else attendance_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_all": attendance_records_all},
    }
    return res


async def post_attendance_records(db: Session, raw_data: schemas.PostAttendanceRecords):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    section_id: int = raw_data.section_id
    marked_by_teacher_id: int = raw_data.marked_by_teacher_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    status: str = raw_data.status
    timestamp: str = raw_data.timestamp

    record_to_be_added = {
        "date": date,
        "status": status,
        "course_id": course_id,
        "timestamp": timestamp,
        "section_id": section_id,
        "student_id": student_id,
        "marked_by_teacher_id": marked_by_teacher_id,
    }
    new_attendance_records = models.AttendanceRecords(**record_to_be_added)
    db.add(new_attendance_records)
    db.commit()
    db.refresh(new_attendance_records)
    attendance_records_inserted_record = new_attendance_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "attendance_records_inserted_record": attendance_records_inserted_record
        },
    }
    return res


async def put_attendance_records_id(
    db: Session, raw_data: schemas.PutAttendanceRecordsId
):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    section_id: int = raw_data.section_id
    marked_by_teacher_id: int = raw_data.marked_by_teacher_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    status: str = raw_data.status
    timestamp: str = raw_data.timestamp

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))
    attendance_records_edited_record = query.first()

    if attendance_records_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "status": status,
            "course_id": course_id,
            "timestamp": timestamp,
            "section_id": section_id,
            "student_id": student_id,
            "marked_by_teacher_id": marked_by_teacher_id,
        }.items():
            setattr(attendance_records_edited_record, key, value)

        db.commit()
        db.refresh(attendance_records_edited_record)

        attendance_records_edited_record = (
            attendance_records_edited_record.to_dict()
            if hasattr(attendance_records_edited_record, "to_dict")
            else vars(attendance_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_edited_record": attendance_records_edited_record},
    }
    return res


async def delete_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_records_deleted = record_to_delete.to_dict()
    else:
        attendance_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_deleted": attendance_records_deleted},
    }
    return res


async def delete_teacher_course_assignments_id(db: Session, id: int):

    query = db.query(models.TeacherCourseAssignments)
    query = query.filter(and_(models.TeacherCourseAssignments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teacher_course_assignments_deleted = record_to_delete.to_dict()
    else:
        teacher_course_assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "teacher_course_assignments_deleted": teacher_course_assignments_deleted
        },
    }
    return res


async def get_class_sections(db: Session):

    query = db.query(models.ClassSections)

    class_sections_all = query.all()
    class_sections_all = (
        [new_data.to_dict() for new_data in class_sections_all]
        if class_sections_all
        else class_sections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_all": class_sections_all},
    }
    return res


async def delete_teachers_id(db: Session, id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teachers_deleted = record_to_delete.to_dict()
    else:
        teachers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_deleted": teachers_deleted},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def put_teachers_id(db: Session, raw_data: schemas.PutTeachersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    department: str = raw_data.department
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))
    teachers_edited_record = query.first()

    if teachers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "user_id": user_id,
            "created_at": created_at,
            "department": department,
        }.items():
            setattr(teachers_edited_record, key, value)

        db.commit()
        db.refresh(teachers_edited_record)

        teachers_edited_record = (
            teachers_edited_record.to_dict()
            if hasattr(teachers_edited_record, "to_dict")
            else vars(teachers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_edited_record": teachers_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_teachers(db: Session):

    query = db.query(models.Teachers)

    teachers_all = query.all()
    teachers_all = (
        [new_data.to_dict() for new_data in teachers_all]
        if teachers_all
        else teachers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_all": teachers_all},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res
