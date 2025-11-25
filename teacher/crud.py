from datetime import datetime
from sqlalchemy import or_ , delete
from .models import Teachers
from .db import get_db

def create_teacher(frist_name: str, last_name: str, subject: str ,  bio: str | None=None):
    teachers= Teachers(
        frist_name=frist_name,
        last_name=last_name,
        subject=subject,
        bio=bio
    )

    with get_db() as session:
        session.add(teachers)
        session.commit()

def get_teacher() -> list[Teachers]:
    with get_db() as session:
        teachers = session.query(Teachers).all()
        
        return teachers
    
def get_one_teacher(teachers_id: int) -> Teachers:
    with get_db() as session:
        teachers = session.query(Teachers).get(teachers_id)
        
        return teachers

def search_teacher_by_first_name(frist_name: str) -> list[Teachers]:
    with get_db() as session:
        teachers = session.query(Teachers).filter(Teachers.frist_name==frist_name).all()
        
        return teachers

def search_teacher_by_name(name: str) -> list[Teachers]:
    with get_db() as session:
        teachers = session.query(Teachers).filter(
            or_(Teachers.frist_name.like(f'%{name}%'), Teachers.last_name.like(f'%{name}%'))
        ).all()
        
        return teachers
    
def update_teacher(
        teacher_id: int | None=None,
        firsr_name: str | None=None,
        last_name: str | None=None,
        bio: str | None=None,
        subject: str | None=None
    ):
       teacher = get_one_teacher(teacher_id)

       if teacher:
           with get_db() as session:
               teacher.frist_name = firsr_name if firsr_name else teacher.frist_name
               teacher.last_name = last_name if last_name else teacher.last_name
               teacher.bio = bio if bio else teacher.bio
               teacher.subject = subject if subject else teacher.subject


               session.add(teacher)
               session.commit()

def delete_teacher(teacher_id: int):
    teacher = get_one_teacher(teacher_id)

    if teacher:
        with get_db() as session:
            session.delete(teacher)
            session.commit()

