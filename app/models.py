import uuid
from datetime import date
from sqlmodel import SQLModel, Field


class Student(SQLModel, table=True):
    __tablename__ = "students"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )
    name: str = Field(index=True)
    email: str = Field(unique=True, index=True)
    age: int
    course: str
    enrollment_date: date