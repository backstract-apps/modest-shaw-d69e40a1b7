from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    department: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTeachers(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    department: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    roll_number: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    status: Optional[str]=None


class ReadStudents(BaseModel):
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    roll_number: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadCourses(BaseModel):
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ClassSections(BaseModel):
    section_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    academic_year: Optional[str]=None
    created_at: Optional[Any]=None


class ReadClassSections(BaseModel):
    section_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    academic_year: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TeacherCourseAssignments(BaseModel):
    teacher_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    academic_year: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTeacherCourseAssignments(BaseModel):
    teacher_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    academic_year: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AttendanceRecords(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    marked_by_teacher_id: Optional[int]=None
    date: Optional[datetime.date]=None
    status: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadAttendanceRecords(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    marked_by_teacher_id: Optional[int]=None
    date: Optional[datetime.date]=None
    status: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True


class Holidays(BaseModel):
    date: Optional[datetime.date]=None
    reason: Optional[str]=None
    is_mandatory: Optional[int]=None
    created_at: Optional[Any]=None


class ReadHolidays(BaseModel):
    date: Optional[datetime.date]=None
    reason: Optional[str]=None
    is_mandatory: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTeachers(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    department: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    roll_number: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    roll_number: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostClassSections(BaseModel):
    section_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    academic_year: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutClassSectionsId(BaseModel):
    id: int = Field(...)
    section_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    academic_year: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeacherCourseAssignments(BaseModel):
    teacher_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    academic_year: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeacherCourseAssignmentsId(BaseModel):
    id: int = Field(...)
    teacher_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    academic_year: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutHolidaysId(BaseModel):
    id: int = Field(...)
    date: Optional[Any]=None
    reason: Optional[str]=None
    is_mandatory: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostHolidays(BaseModel):
    date: Optional[Any]=None
    reason: Optional[str]=None
    is_mandatory: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: int = Field(...)
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    department: Optional[str]=None
    semester: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendanceRecords(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    marked_by_teacher_id: Optional[int]=None
    date: Optional[Any]=None
    status: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: int = Field(...)
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    section_id: Optional[int]=None
    marked_by_teacher_id: Optional[int]=None
    date: Optional[Any]=None
    status: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeachersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    department: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetHolidaysIdQueryParams(BaseModel):
    """Query parameter validation for get_holidays_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTeacherCourseAssignmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_teacher_course_assignments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClassSectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_class_sections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTeachersIdQueryParams(BaseModel):
    """Query parameter validation for get_teachers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClassSectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_class_sections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHolidaysIdQueryParams(BaseModel):
    """Query parameter validation for delete_holidays_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeacherCourseAssignmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_teacher_course_assignments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeachersIdQueryParams(BaseModel):
    """Query parameter validation for delete_teachers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
