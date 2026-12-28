@app.get(
    "/db-session-test",
    response_model=list[TaskResponse]
)
def get_tasks(db: Session = Depends(get_db)):

    statement = select(Task)

    tasks = db.scalars(statement).all()

    return tasks