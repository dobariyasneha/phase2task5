import uuid
from datetime import date
from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    age: int = Field(ge=1, le=120)
    course: str
    enrollment_date: date


class StudentUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    age: int | None = Field(default=None, ge=1, le=120)
    course: str | None = None
    enrollment_date: date | None = None


class StudentRead(BaseModel):
    id: uuid.UUID
    name: str
    email: EmailStr
    age: int
    course: str
    enrollment_date: date
