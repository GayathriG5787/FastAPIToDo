from pydantic import BaseModel
from datetime import datetime

class TaskCreate(BaseModel):

    title: str

    description: str | None = None

    due_date: datetime | None = None

class TaskUpdate(BaseModel):

    title: str | None = None

    description: str | None = None

    is_completed: bool | None = None
    
    due_date: datetime | None = None

# Structure of data that API sends back to the frontend
class TaskResponse(BaseModel):

    id: int

    title: str

    description: str | None

    is_completed: bool

    created_at: datetime

    due_date: datetime | None

    model_config = {
        "from_attributes": True
    }