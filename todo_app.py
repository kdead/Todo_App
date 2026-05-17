# this list will store the tasks
tasks = []

def display_menu():
    """Display the main menu options to the user."""
    print("\n===== To-Do List App =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")
    print("==========================")

def add_task():
    """Prompts the user to enter a task and adds it to the list."""
    task = input("Enter the task you want to add: ")
    tasks.append(task)
    print(f"'{task}' has been added to your list!")    

def view_tasks():
    """Displays all tasks currently in the list""" 
    if len(tasks) == 0:
        print("You have no tasks to view!")
    else:
        print("\n===== Your Tasks =====")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
        print("==========================")        

def delete_task():
    """Prompts the user to select a task to delete from the list."""
    if len(tasks) == 0:
        print("You have no tasks to delete!")
    else:
        view_tasks()
        try:
            task_number = int(input("Enter the task number you want to delete: "))
            if task_number < 1 or task_number > len(tasks):
                print("That task number doesn't exist!")
            else:        
                removed_task = tasks.pop(task_number - 1)
                print(f" '{removed_task}' has been deleted!")
        except ValueError:
           print("Invalid input! Please enter a number.")     

def main():           
    """Main function that runs the app loop""" 
    print("Welcome to your To-Do List App!")
    while True:
        try:
            display_menu()
            choice = int(input("Enter your choice: "))         
            if choice == 1:
                add_task()
            elif choice == 2:
                view_tasks()
            elif choice == 3:
                delete_task()
            elif choice == 4:
                print("Goodbye! Stay Productive!")
                break         
            else:
                print("Invalid choice! Please select 1, 2, 3, or 4.")
        except ValueError:
            print("Invalid input! Please enter a number.")    

main()
