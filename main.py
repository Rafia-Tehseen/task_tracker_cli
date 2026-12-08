
import json
from pathlib import Path
from datetime import datetime

file_path = Path("data.json")

# Check whether JSON file exists
if not file_path.exists():
    data = []
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

    print("New JSON file created")
else:
    with open(file_path, "r") as file:
        data = json.load(file)
task = {
    'id': 0,
    'description': '',
    'status': '',
    'createdAt': '',
    'updatedAt': ''
}

opt = input(
    "What do you want to do today:\n"
    "1. Press 'A' to Add a task\n"
    "2. Press 'U' to Update the task\n"
    "3. Press 'D' to Delete a task\n"
    "4. Press 'T' to list all the tasks\n"
    "5. Press 'SD' to list all the Done tasks\n"
    "6. Press 'SP' to list all In progress tasks\n"
    "7. Press 'SN' to list all In progress tasks\n"

)

if opt == 'A':
    print("Enter details of the task you want to add")

    task['id'] = max(
        (t['id'] for t in data), default=0
    ) + 1

    task['description'] = input(
        "Add description of the task: "
    )
    ch = int(input("Press '1' to mark task as In progress \n"
                   "Press '2' to mark task as Done \n"
                   "Press '3' to mark task as Not done \n"))
    if ch == 1:
        task['status'] = "In progress"
    elif ch == 2:
        task['status'] = "Done"
    elif ch == 3:
        task['status'] = "Not done"
    task['createdAt'] = datetime.now().isoformat()
    task['updatedAt'] = datetime.now().isoformat()

    data.append(task)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Task {task['id']} added successfully")

elif opt == 'U':
    print("Update a task")
    i = int(input("Enter the task id of the task you wanna update: "))
    found = False
    for t in data:
        if t['id'] == i:
            print(f"Task description is {t['description']} with status {t['status']}")
            found = True
            cho = input("What do you want to update write \"D\" to update description write \"S\" to update Status: ")
            if cho == 'D':
                t['description'] = input(f"Write the updated description you want to add to your task {i}: ")
                t['updatedAt'] = datetime.now().isoformat()
                print("Task description updated")

            elif cho == 'S':
                t['status'] = print(f"Write the updated status you want to add to your task {i}: ")
                ch = int(input("Press '1' to mark task as In progress \n"
                           "Press '2' to mark task as Done \n"
                           "Press '3' to mark task as Not done \n"))
                if ch == 1:
                    task['status'] = "In progress"
                elif ch == 2:
                    task['status'] = "Done"
                elif ch == 3:
                    task['status'] = "Not done"        
                    t['updatedAt'] = datetime.now().isoformat()
                    print("Task status updated")
                else:
                    print("Invalid Input")
    if not found:
        print(f"Task with id {i} does not exist")
    with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

elif opt == 'D':
    print("Delete a task")
    i = int(input("Enter the task id of the task you wanna delete: "))
    found = False
    for t in data:
        if t['id'] == i:
            print(f"Task description is {t['description']} with status {t['status']}")
            found = True
            data = [item for item in data if item.get('id') != i]
            print(f"Task with id {i} has been deleted")
    if not found:
        print(f"Task with id {i} does not exist")
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)
elif opt == 'T':
    i = 1
    for t in data:
        print(f"{i}. {t['description']} (Task ID {t['id']})")
        i = i + 1
elif opt == 'SD':
    i = 1
    print("List of tasks with status Done")
    for t in data:
        if t['status'] == 'Done':
            print(f"{i}. {t['description']} (Task ID {t['id']})")
            i = i + 1
elif opt == 'SP':
    i = 1
    print("List of tasks with status In progress")
    for t in data:
        if t['status'] == 'In progress':
            print(f"{i}. {t['description']} (Task ID {t['id']})")
            i = i + 1
elif opt == 'SN':
    i = 1
    print("List of tasks with status Not done")
    for t in data:
        if t['status'] == 'Not done':
            print(f"{i}. {t['description']} (Task ID {t['id']})")
            i = i + 1
else:
    print("Invalid Input")
