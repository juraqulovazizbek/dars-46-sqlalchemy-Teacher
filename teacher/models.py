from datetime import datetime
from sqlalchemy import (
    Column , Integer , String , Date ,DateTime , Text
)
from .db import Base

class Teachers(Base):
    __tablename__ = 'Teachers'

    teacher_id = Column('id' ,Integer , primary_key=True ,nullable=False)
    frist_name = Column('frist_name' , String(length=64) ,nullable=False)
    last_name  = Column('last_name' , String(length=64)  ,nullable=False)
    bio        = Column('bio', Text)
    subject    = Column('subject' , String(length=128)  , nullable=False)

    create_at  = Column('create_at' , DateTime , default=datetime.now)
    update_at  = Column('update_at' , DateTime , default=datetime.now , onupdate=datetime.now)

    def __repr__(self):
        return f'Teacher(id={self.teacher_id} , name={self.frist_name} {self.last_name} , subject={self.subject})'
    
    def __str__(self):
        return f'Teacher(id={self.teacher_id} , name={self.frist_name} {self.last_name} , subject={self.subject})'