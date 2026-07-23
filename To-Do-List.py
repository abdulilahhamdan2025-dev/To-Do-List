tasks_list = []

def display_task():   # <-- طلعناها برا عشان الكل يشوفها
    if len(tasks_list) >= 1:
        print("---Your Tasks---")
        for i, task in enumerate(tasks_list, 1):  # احسن من index
            print(f"{i}- {task}")
    else:
        print("The list is empty!!")

while True:
    
    print("===To-Do-List===")
    print("""
    1.Display tasks
    2.Add task
    3.Delete task
    4.Exit
    """)
    user_choice = int(input("Choose a number..."))

    if user_choice == 2:
        user_task = input("Write the task:")
        tasks_list.append(user_task)
        print("\033[92m Task added successfully \033[0m")

    elif user_choice == 1:
        display_task()  # نناديها بس

    elif user_choice == 3:
        if len(tasks_list) >= 1:
            display_task()
            delete_task = int(input("choose the task number to delete it..")) - 1  # صلحت الاملاء

            if delete_task in range(len(tasks_list)):
                tasks_list.pop(delete_task)  # pop احسن من remove
                print("\033[91m Task deleted \033[0m")
            else:
                print("invalid choice!!")
        else:
            print("There is no items yet")

    elif user_choice == 4:
        print("===Exit===")
        break
    else:
        print("invalid options")