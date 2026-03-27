import datetime

from sqlalchemy import Column, String, DateTime, Integer, Boolean
from sqlalchemy.orm import relationship

from database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True,index=True)
    username = Column(String, nullable=False)
    email = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False)
    password = Column(String, nullable=False)
    tasks = relationship("Task", back_populates="user")