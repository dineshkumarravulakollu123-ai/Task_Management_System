Task Management REST API

Project Description

A Task Management REST API developed using Python, FastAPI, and MySQL. It allows users to create, view, update, and delete tasks.

Technologies Used

- Python
- FastAPI
- MySQL
- MySQL Connector
- SQLAlchemy
- Uvicorn
- Swagger UI

Features

- Create a new task
- View all tasks
- Retrieve a task by ID
- Update an existing task
- Delete a task
- Input validation
- HTTP error handling

API Endpoints

Method| Endpoint| Description
POST| /tasks/| Create task
GET| /tasks/| View all tasks
GET| /tasks/{task_id}| View task by ID
PUT| /tasks/{task_id}| Update task
DELETE| /tasks/{task_id}| Delete task

How to Run

1. Install the required packages.
2. Configure MySQL credentials in "database.py".
3. Start the API:

python -m uvicorn api:app --reload

4. Open Swagger UI:

"http://127.0.0.1:8000/docs"

Database

MySQL database: "task_management"

Table: "tasks"

Developer

Final-year B.Tech CSE (Data Science) student.