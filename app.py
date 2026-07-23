tasks_list=[]
while True:
    
    print("===To-Do-List===")
    print("""
    1.Display tasks
    2.Add task
    3.Delete task
    4.Exit
    """)
    user_choice=int(input("Choose a number..."))
    if user_choice==2:
        user_task=input("Write the task:")
        print("the task added successfully.")
        tasks_list.append(user_task)
    elif user_choice==1:
        def display_task():
            if len(tasks_list)>=1:
                print("---Your Tasks---")
                for task in tasks_list:
                    print(f"{tasks_list.index(task)+1}- {task}")
            else:
                print("The list is empty!!")
        display_task()
    elif user_choice==3:
        if len(tasks_list)>=1:
            display_task()
            delet_task=int(input("choose the task number to delet it.."))-1

            if delet_task in range(len(tasks_list)):
                tasks_list.remove(tasks_list[delet_task])
                print("Task deleted successfully")
            else:
                print("invalid choice!!")
        else:
            print("There is no items yet")

    elif user_choice==4:
        print("===Exit===")
        break
    else:
        print("invalid options")

    
            
                         





