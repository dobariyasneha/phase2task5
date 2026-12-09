import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.database import get_session
from app.models import Student
from app.schemas import StudentCreate, StudentUpdate, StudentRead

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
async def create_student(
    student_data: StudentCreate,
    session: AsyncSession = Depends(get_session),
):
    existing = await session.exec(
        select(Student).where(Student.email == student_data.email)
    )
    existing_student = existing.first()

    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A student with this email already exists.",
        )

    student = Student(**student_data.model_dump())
    session.add(student)
    await session.commit()
    await session.refresh(student)

    return student


@router.get("/", response_model=list[StudentRead])
async def get_all_students(
    session: AsyncSession = Depends(get_session),
):
    result = await session.exec(select(Student))
    return result.all()


@router.get("/{student_id}", response_model=StudentRead)
async def get_student(
    student_id: uuid.UUID,
    session: AsyncSession = Depends(get_session),
):
    student = await session.get(Student, student_id)

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )

    return student


@router.put("/{student_id}", response_model=StudentRead)
async def update_student(
    student_id: uuid.UUID,
    student_data: StudentUpdate,
    session: AsyncSession = Depends(get_session),
):
    student = await session.get(Student, student_id)

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )

    update_data = student_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    session.add(student)
    await session.commit()
    await session.refresh(student)

    return student


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(
    student_id: uuid.UUID,
    session: AsyncSession = Depends(get_session),
):
    student = await session.get(Student, student_id)

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )

    await session.delete(student)
    await session.commit()
