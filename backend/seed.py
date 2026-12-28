from datetime import datetime, timedelta, timezone

from database import SessionLocal
from models import Task

def seed_tasks():
    db = SessionLocal()

    try:
        tasks = [
            Task(
                title="Learn FastAPI",
                description="Implement To Do List Application",
                is_completed=False,
                due_date=datetime.now(timezone.utc) + timedelta(days=3)
            ),
        ]

        db.add_all(tasks)

        db.commit()

        print("Sample tasks inserted successfully")

    except Exception as e:
        db.rollback()
        print(f"Error inserting sample data: {e}")
    
    finally:
        db.close()

if __name__=="__main__":
    seed_tasks()