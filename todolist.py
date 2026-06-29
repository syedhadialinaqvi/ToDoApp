print("====================================")
print("        PYTHON TO-DO LIST")
print("====================================")

listTodo = []

while True:

    print("\n------------------------------------")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Clear All Tasks")
    print("5. Exit")
    print("------------------------------------")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\n========== ADD TASK ==========")
        task = input("Enter task: ")
        listTodo.append(task)
        print("✔ Task added successfully!")

    elif choice == 2:
        print("\n========== YOUR TASKS ==========")

        if len(listTodo) == 0:
            print("No tasks available!")
        else:
            for number, task in enumerate(listTodo, start=1):
                print(f"{number}. {task}")

    elif choice == 3:
        print("\n========== DELETE TASK ==========")

        if len(listTodo) == 0:
            print("No tasks to delete!")
        else:
            for number, task in enumerate(listTodo, start=1):
                print(f"{number}. {task}")

            choice = int(input("Enter task number to delete: "))
            index = choice - 1
            listTodo.pop(index)
            print("✔ Task deleted successfully!")

    elif choice == 4:
        print("\n========== CLEAR ALL TASKS ==========")
        listTodo.clear()
        print("✔ All tasks cleared successfully!")

    elif choice == 5:
        print("\nGoodbye! 👋")
        break

    else:
        print("Invalid choice! Please try again.")