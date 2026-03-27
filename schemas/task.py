import datetime

from pydantic import BaseModel
class TaskCreate(BaseModel) :
    title: str
    description: str = ""

class TaskResponse(BaseModel) :
    id: int
    completed: bool
    title: str
    description: str = ""
    class Config:
        from_attributes = True
