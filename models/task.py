import datetime

from sqlalchemy import Column, String, Integer, Boolean, true, ForeignKey, DateTime
from sqlalchemy.orm import relationship

from database import Base

class Task(Base):
    __tablename__ = 'tasks'
    id=Column(Integer, primary_key=True, index=True)
    title=Column(String, nullable=False)
    description=Column(String, nullable=False)
    completed=Column(Boolean, default=False)
    created_at=Column(DateTime, default=datetime.datetime.utcnow)
    user_id=Column(Integer, ForeignKey('users.id'))
    user = relationship("User", back_populates="tasks")