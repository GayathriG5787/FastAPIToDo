from datetime import datetime, timedelta, timezone

from database import SessionLocal
from models import Task


def seed_tasks():

    db = SessionLocal()

    try:
        tasks = [
            Task(
                title="Learn FastAPI",
                description="Understand routing and endpoints",
                is_completed=False,
                due_date=datetime.now(timezone.utc) + timedelta(days=3)
            ),

            Task(
                title="Learn SQLAlchemy",
                description="Understand ORM and database operations",
                is_completed=True
            ),

            Task(
                title="Implement CRUD Operations",
                description="Create, Read, Update and Delete tasks",
                is_completed=False,
                due_date=datetime.now(timezone.utc) + timedelta(days=7)
            ),

            Task(
                title="Learn Pydantic",
                description="Understand schemas and validation",
                is_completed=True
            ),

            Task(
                title="Integrate React Frontend",
                description="Connect React with FastAPI",
                is_completed=False
            )
        ]

        db.add_all(tasks)

        db.commit()

        print("Sample tasks inserted successfully!")

    except Exception as e:

        db.rollback()

        print(f"Error inserting sample data: {e}")

    finally:

        db.close()


if __name__ == "__main__":
    seed_tasks()