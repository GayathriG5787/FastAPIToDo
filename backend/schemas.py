from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreate(BaseModel):

    # Field() allows us to define additional validation rules for a field.
    title: str = Field(max_length=200)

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

    # Pydantic configuration that allows Pydantic to read data from oject's attribute instead of requiring a dictionary
    model_config = {
        "from_attributes": True
    }

# model_dump() => Pydantic method used to convert Pydantic model instance to a Python dictionary. 

# model_validate() => Pydantic method used to validate data and convert it into Pydantic model instance (reverse of model_dump())