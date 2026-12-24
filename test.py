from database import get_connection
from database import get_connection

def add_tasks():
    title = input("Enter task title: ")
    description = input("Enter description: ")
    priority = input("Enter priority: ")

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO tasks (title, description, priority, status)
    VALUES (%s, %s, %s, %s)
    """

    values = (title, description, priority, "Pending")

    cursor.execute(query, values)
    connection.commit()

    print("Task added successfully!")

    cursor.close()
    connection.close()