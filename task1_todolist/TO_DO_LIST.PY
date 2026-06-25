task=[]
def display():
    print("-------- To-Do List --------")
    print("1. Add a task")
    print("2. View tasks")  
    print("3. Mark a task as completed")
    print("4. Delete a task")   
def add_task(tasks):
    task_name = input("Enter the task name: ")
    tasks.append({"name": task_name, "completed": False})
    print(f"'{task_name}' added successfully.")
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        print("Tasks:")
        for index, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{index}. {task['name']} - {status}")
def mark_task_completed(tasks):
    view_tasks(tasks)
    task_index = int(input("Enter the task number to mark as completed: ")) - 1
    if 0 <= task_index < len(tasks):
        tasks[task_index]["completed"] = True
        print(f"'{tasks[task_index]['name']}' marked as completed.")
    else:
        print("Invalid task number.")
def delete_task(tasks):
    view_tasks(tasks)
    task_index = int(input("Enter the task number to delete: ")) - 1
    if 0 <= task_index < len(tasks):
        deleted_task = tasks.pop(task_index)
        print(f"'{deleted_task['name']}' deleted successfully.")
    else:
        print("Invalid task number.")

flag=True
while flag:
    display()
    choice = input("Enter your choice (1-4) or 'q' to quit: ")
    if choice == '1':
        add_task(task)
    elif choice == '2':
        view_tasks(task)
    elif choice == '3':
        mark_task_completed(task)
    elif choice == '4':
        delete_task(task)
    elif choice.lower() == 'q':
        flag=False
        print("Exiting the To-Do List. Goodbye!")
    else:
        print("Invalid choice. Please try again.")