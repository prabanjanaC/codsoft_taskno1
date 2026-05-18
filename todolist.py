tasks = []
while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task Added!")
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(i + 1, tasks[i])
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to update.")
        else:
            for i in range(len(tasks)):
                print(i + 1, tasks[i])

            num = int(input("Enter task number to update: "))
            new_task = input("Enter new task name: ")
            tasks[num - 1] = new_task
            print("Task Updated!")
    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            for i in range(len(tasks)):
                print(i + 1, tasks[i])

            num = int(input("Enter task number to delete: "))
            tasks.pop(num - 1)
            print("Task Deleted!")
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")