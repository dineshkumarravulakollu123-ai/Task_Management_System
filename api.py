from fastapi import FastAPI,HTTPException
from typing import Literal
from pydantic import BaseModel,Field

from database import get_connection

app = FastAPI()

class Task(BaseModel):
    title: str = Field(..., min_length=1,max_length = 100 )
    description: str
    priority: Literal["high","medium","low"]
    status:str="pending"

@app.get("/")
def home():
    return {"message": "Task Management API is running!"}

@app.post("/tasks/",status_code=201)
def add_task(task: Task):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO tasks (title, description, priority, status)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        task.title,
        task.description,
        task.priority,
       task.status
    )

    cursor.execute(query, values)
    connection.commit()

    task_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "message": "Task added successfully!",
        "task_id": task_id
    }
@app.get("/tasks/")
def get_tasks():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return {"tasks": results}
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM tasks WHERE task_id = %s"
    cursor.execute(query, (task_id,))

    task = cursor.fetchone()

    cursor.close()
    connection.close()

    if task is None:
        raise HTTPException(status_code=404,
                            detail="task not found!")
    return {"task": task}
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE tasks
    SET title = %s, description = %s, priority = %s
    WHERE task_id = %s
    """

    values = (
        task.title,
        task.description,
        task.priority,
        task_id
    )

    cursor.execute(query, values)
    connection.commit()
    if cursor.rowcount == 0:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404,
                            detail="task not found!")

    cursor.execute(
        "SELECT * FROM tasks WHERE task_id = %s",
        (task_id,)
    )
    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result is None:
        return {"message": "Task not found!"}

    return {"message": "Task updated successfully!"}
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM tasks WHERE task_id = %s"

    cursor.execute(query, (task_id,))
    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404,
                            detail="task not found")
    cursor.close()
    connection.close()

    return {"message": "task deletfed successfully!"}

@app.get("/tasks/status/{status}")
def get_tasks_by_status(status: str):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM tasks WHERE status = %s"
    cursor.execute(query, (status,))

    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    return tasks
