
l=[]
def add_task():
    task=input("enter your Task: ")
    if task=="":
        print("task cannot be empty")
    else:
        l.append([task,"pending"])
        print("Task added successfully!")
# add_task()
# add_task()
# add_task()
# # print(l)

# _____VIEW TASK_______

def view_task():
    if l==[]:
        print("your task list is empty")
    for i in range(len(l)):
        print(i+1,".",l[i][0],"-",l[i][1])
# view_task()

#------REMOVE TASK--------

def remove():
    if l==[]:
        print("no task available to remove!")
        return
    
    serial_num=int(input("which Task do you want to remove? enter that serial number: "))
    if serial_num>=1 and serial_num<=len(l):
        l.pop(serial_num-1)
        print("remove your Task successfully!")
        view_task()
    else:
        print("INVALID SERIAL NUMBER!! Enter valid serial number:")
# remove()

#-------UPDATE TASK-------

def update():
    if l==[]:
        print("NO TASK AVAILABLE TO UPDATE!")
        return
    serial_no=int(input("which Task do you want to update? Enter serial number: "))
    if serial_no>=1 and serial_no<=len(l):
        new_task=input("ENTER YOUR NEW TASK: ")
        if new_task=="":
            print("updated task cant be empty")
        else:
            l[serial_no-1][0]=new_task
            print("update successfully!")
            view_task()
    else:
        print("INVALID SERIAL NUMBER!")
        
# update()

#-------COMPLETE TASK---------

def complete_task():
    if l==[]:
        print("task list is empty!")
        return
    view_task()
    serial_no=int(input("enter serial no. which u wnat to update your status!"))
    if serial_no>=1 and serial_no<=len(l):
            l[serial_no-1][1]="completed"
            view_task()
            print("successfully status updated",l[serial_no-1][1])
      
    else:
        print("INVLID INPUT!")
# complete_task()

#------MAIN MENU------


def main_menu():
    while True:
        print("WHAT DO YOU WANT TO DO?")
        print("1. Add Task\n 2. VIEW TASK\n 3. REMOVE TASK\n 4. UPDATE TASK\n 5. MARK TASK AS COMPLETED\n 6. EXIT")
        user_choice=int(input("enter that serial number which you want to do: "))
        if user_choice>=1 and user_choice<=6:
            if user_choice==1:
                add_task()
            elif user_choice==2:
                view_task()
            elif user_choice==3:
                remove()
            elif user_choice==4:
                update()
            elif user_choice==5:
                complete_task()
            elif user_choice==6:
                break
        else:
            print("INVALID CHOICE!")
main_menu()
