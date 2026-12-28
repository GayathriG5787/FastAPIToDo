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