from pydantic import BaseModel, ConfigDict
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class TaskCreate(BaseModel):
    title: str
    description: str
    priority: str
    status: str
    due_date: datetime


class TaskResponse(TaskCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)