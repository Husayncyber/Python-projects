



tasks = []

# 1. Load old tasks
try:
    with open("task_manager.txt", "r") as file:
        for line in file:
            contents = line.strip().split(" - ")

            if len(contents) == 2:
                task_name = contents[0].split(". ", 1)[1]
                process = contents[1]
                tasks.append([task_name, process])

except FileNotFoundError:
    tasks = []


while True:

    print("\n===== TASK MANAGER =====")
    print("1. Add new task")
    print("2. See tasks list")
    print("3. Edit task")
    print("4. Finish the process")

    quest1 = int(input("\nChoose >>> "))

    if quest1 == 1:

        task1 = input("\nEnter the task >>> ")

        process = input(
            "Finished = a / not finished = b >>> "
        ).lower()

        if process == "a":
            process = "Finished"

        elif process == "b":
            process = "not finished"

        else:
            print("Invalid status!")
            continue

        tasks.append([task1, process])

        # Save all tasks
        with open("task_manager.txt", "w") as f:
            for number, task in enumerate(tasks, start=1):
                f.write(f"{number}. {task[0]} - {task[1]}\n")

        number = len(tasks)
        print("Task number", number, "successfully added!")

    elif quest1 == 2:

        with open("task_manager.txt", "r") as f:
            contents = f.read()

        print(contents)

    elif quest1 == 3:

        num = int(input("Enter the task number you want to edit: "))

        if 1 <= num <= len(tasks):

            new_task = input("Enter the new task: ")

            tasks[num - 1][0] = new_task

            with open("task_manager.txt", "w") as file:
                for number, task in enumerate(tasks, start=1):
                    file.write(
                        f"{number}. {task[0]} - {task[1]}\n"
                    )

            print("Congratulations, task successfully edited!")

        else:
            print("Invalid task number!")

    elif quest1 == 4:

        print("Tasks are saved. Thank you!")
        break

    else:
        print("Invalid choice!")
