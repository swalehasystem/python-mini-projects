tasks=[]
completed_task=[]
while True:
    print("====== TO-DO LIST =====")
    print("1.Add a task")
    print("2.View all task")
    print("3.Mark a task as completed")
    print("4.Delete a task")
    print("5.Exit")
    try:
        choice=int(input("Enter your choice:"))
        if choice==5:
            print("Exiting")
            break
        elif choice==1:
            task=input("Enter a task:")
            tasks.append(task)
            print("Task added successfully!")
        elif choice==2:
            if(len(tasks)==0):
                print("No task in to-do list")
            else:
                for i,task in enumerate(tasks,start=1):#enumerate() is a built-in Python function that gives you two things while looping through a sequence
                    if task in completed_task:
                        status="Completed"
                    else:
                        status="Pending"
                    print(f"{i}.{task} - {status}")
        elif choice==3:
            complete=input("Enter a task which is completed:")
            if complete in task:
                completed_task.append(complete)
            else:
                print("Task not found")
        elif choice==4:
            _task=input("Enter a task to delete in to-do list:")
            try:
                tasks.remove(_task)
                print("Task deleted successfully!")
            except ValueError:
                print("Task is not found in the to-do list")
            try:
                completed_task.remove(_task)
            except:
                print("Task is not in list of completed task")
    except ValueError:
            print("Invalid Choice.")
            