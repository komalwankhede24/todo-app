import json

try:
    with open("tasks.json", encoding="utf-8") as file:
        task_list=json.load(file)
except FileNotFoundError:
    task_list = []
except json.JSONDecodeError:
    print("tasks.json is damaged. Fix or delete it.")
    raise SystemExit

def add_task(task_title):
    if task_title.strip() == "":
        print("empty task title")
        return
    task_list.append({"title":task_title,"done":False})
    print("your task is sucessfully added")
    update_tasks(task_list)
    return

def show_task():
    print("this is task list")
    for number, task in enumerate(task_list, start=1):
        status = "done" if task["done"] else "not done"
        print(number, task["title"],"-", status)
    return

def mark_as_done(title):
    for task in task_list:
        if task["title"] == title:
            task["done"] = True
            update_tasks(task_list)
            print("task update sucessfully")
            return
        
    print(f"dont find the task name a {title}")


def delete_task(title):
    for task in task_list:
        if task["title"] == title:
            task_list.remove(task)
            print("task is deleted sucessfully")
            update_tasks(task_list)
            return
    print(f"dont find the task name a {title}")


def update_tasks(task_list):
    with open("tasks.json","w", encoding="utf-8") as file:
        json.dump(task_list, file, indent=2)

while True:
    print("MENU\n" \
        "1-add task\n" \
        "2-show task\n" \
        "3-mark task as done\n" \
        "4-delete task\n" \
        "5-quit")
    try:
        user_input=int(input("enter your choose number(ex:3): "))
    except ValueError:
        print("Enter number in between 1 to 5")
        continue
    if user_input == 5:
        print("program end")
        break
    elif user_input == 1:
        task_title = input("input task title: ")
        add_task(task_title)
    elif user_input == 2:
        show_task()
    elif user_input == 3:
        title = input("which task is done ")
        mark_as_done(title)
    elif user_input == 4:
        title = input("which task do you want to delete ")
        delete_task(title)