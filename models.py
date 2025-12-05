from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Teachers(Base):
    __tablename__ = 'teachers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    department = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Students(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    section_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    roll_number = Column(String, primary_key=False )
    department = Column(String, primary_key=False )
    semester = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )


class Courses(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    course_code = Column(String, primary_key=False )
    course_name = Column(String, primary_key=False )
    department = Column(String, primary_key=False )
    semester = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ClassSections(Base):
    __tablename__ = 'class_sections'
    id = Column(Integer, primary_key=True, autoincrement=True )
    section_name = Column(String, primary_key=False )
    department = Column(String, primary_key=False )
    semester = Column(Integer, primary_key=False )
    academic_year = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class TeacherCourseAssignments(Base):
    __tablename__ = 'teacher_course_assignments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    teacher_id = Column(Integer, primary_key=False )
    course_id = Column(Integer, primary_key=False )
    section_id = Column(Integer, primary_key=False )
    academic_year = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class AttendanceRecords(Base):
    __tablename__ = 'attendance_records'
    id = Column(Integer, primary_key=True, autoincrement=True )
    student_id = Column(Integer, primary_key=False )
    course_id = Column(Integer, primary_key=False )
    section_id = Column(Integer, primary_key=False )
    marked_by_teacher_id = Column(Integer, primary_key=False )
    date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    timestamp = Column(DateTime, primary_key=False )


class Holidays(Base):
    __tablename__ = 'holidays'
    id = Column(Integer, primary_key=True, autoincrement=True )
    date = Column(Date, primary_key=False )
    reason = Column(String, primary_key=False )
    is_mandatory = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


