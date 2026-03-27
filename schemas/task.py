from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: str = ""

class TaskUpdate(BaseModel):
    title: str
    description: str = ""
    completed: bool = False

class TaskResponse(BaseModel):
    id: int
    completed: bool
    title: str
    description: str = ""
    user_id: int
    class Config:
        from_attributes = True