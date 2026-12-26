'''from database import get_connection

connection = get_connection()

if connection.is_connected():
    print("MySQL connected successfully!")

connection.close()'''

from database import get_connection

def add_tasks():
    title = input("Enter task title: ")
    description = input("Enter description: ")
    priority = input("Enter priority: ")

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO tasks (title, description, priority)
    VALUES (%s, %s, %s)
    """

    values = (title, description, priority)

    cursor.execute(query, values)
    connection.commit()

    print("Task added successfully!")

    cursor.close()
    connection.close()