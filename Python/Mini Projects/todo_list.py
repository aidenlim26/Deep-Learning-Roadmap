#Create a simple to-do list application where users can add, remove, and mark tasks as complete. This project will help you practice working with lists and user input.

task_list = []
completed_tasks = []

run_task_list = True

def add_task(task):
    task = task.strip()

    if len(task) > 0:
        task_list.append(task)

def remove_task(task):
    if task in task_list:
        task_list.remove(task)
    else:
        print("Task not found")

def mark_complete(task):
    if task in task_list:
        remove_task(task)
        completed_tasks.append(task)
    else:
        print("Task not found")


def get_task_list():
    print(task_list)

def get_completed_task_list():
    print(completed_tasks)

def main():
    while run_task_list == True:
        print("1. Add task")
        print("2. Remove task")
        print("3. Mark task as completed")
        print("4. Display task list")
        print("5. Display completed task list")

        option = str(input("Enter your choice of action: "))

        if option == "1":
            task = str(input("Please enter the task you want added: "))
            add_task(task)
            print("Done!")
            continue

        if option == "2":
            task = str(input("Please enter the task you want removed: "))
            remove_task(task)
            print("Done!")
            continue

        if option == "3":
            task = str(input("Please enter the task you want marked as complete: "))
            mark_complete(task)
            print("Done!")
            continue

        if option == "4":
            get_task_list()
            continue

        if option == "5":
            get_completed_task_list()
            continue

main()



