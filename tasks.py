from database import get_connection
tasks = []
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
   
def view_tasks():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")
    results = cursor.fetchall()

    if not results:
        print("No tasks available!")
    else:
        for task in results:
            print("\nTask ID:", task[0])
            print("Title:", task[1])
            print("Description:", task[2])
            print("Priority:", task[3])
            print("Status:", task[4])

    cursor.close()
    connection.close()
def update_task():
    try:
        task_id = int(input("Enter Task ID to update: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    title = input("Enter new title: ")
    description = input("Enter new description: ")
    priority = input("Enter new priority: ")

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE tasks
    SET title = %s, description = %s, priority = %s
    WHERE task_id = %s
    """

    values = (title, description, priority, task_id)

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount > 0:
        print("Task updated successfully!")
    else:
        print("Task ID not found!")

    cursor.close()
    connection.close()
def delete_task():
    try:
        task_id = int(input("Enter Task ID to delete: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM tasks WHERE task_id = %s"

    cursor.execute(query, (task_id,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Task deleted successfully!")
    else:
        print("Task ID not found!")

    cursor.close()
    connection.close()
def display_menu():
    print("\n=====TASK MANAGEMENT SYSTEM =====")
    print("1. Add Task")
    print("2.View Tasks")
    print("3.Update Task")
    print("4.Delete Task")
    print("5.Exit")
while True:
    display_menu()
    choice = input("Enter your choice:").strip()
    if choice =="1":
       add_tasks()
    elif choice == "2":
        view_tasks()
    elif choice=="3":
        update_task()
    elif choice=="4":
        delete_task()
    elif choice=="5":
        print("Thank You")
        break
    else:
        print("Invalid choice !")

