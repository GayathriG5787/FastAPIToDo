from datetime import datetime

from sqlalchemy import (
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    func,
    text
)

from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Task(Base):

    __tablename__ = "tasks"

    # Primary key
    # int inside Mapped is Python Datatype
    # Integer inside mapped_column() is DB datatype
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    # Task title
    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    # Task description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Task completion status
    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        # sqlalchemy supplies False
        default=False,
        # postgresql supplies False
        server_default=text("false"),
        nullable=False
    )

    # Task creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Task deadline
    due_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )