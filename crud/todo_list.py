def read_todo_list():
    try:
        # with open("todo.txt" , 'r') as file:
        read_data = open("todo.txt" , "r")
        tasks = [line.strip()  for line in read_data.readlines()]
    except FileNotFoundError:
        print("No such file or directory")

        tasks = []

    return tasks

def write_todo_list(tasks):
    try:
        write_data = open("todo.txt" , 'w')
        for task in tasks:
               write_data.write(task + '\n')
    except FileNotFoundError:
        print("No such file or directory")


while True:
    print("\nTask Menu:")
    print("1. All Tasks")
    print("2. Add New Task")
    print("3. Delete Task")
    print("4. Exits From Task")

    choice = input("Enter your choice:")

    if choice == "1":
        tasks = read_todo_list()

        if not tasks:
            print("No task found")
        else:
            print("\nYour tasks:\n")
            for i, task in enumerate(tasks , 1):
                print(i , task)


    elif choice == "2":
        new_task = input("Enter Task:").strip()
        tasks = read_todo_list()
        tasks.append(new_task)
        write_todo_list(tasks)

    elif choice == "3":
        tasks = read_todo_list()

        if not tasks:
            print("No task found")

        for i , task in enumerate(tasks , 1):
            print(f"\n{i}. {task}")

        task_number = int(input("Enter task number:"))

        if 1 <= task_number <= len(tasks):
            remove_task = tasks.pop(task_number -1)
            write_todo_list(tasks)

            print(f"{remove_task} is removed")

        else:
            print("Invalid task number")

    elif choice == "4":
        print("Thank you for playing!")
        break