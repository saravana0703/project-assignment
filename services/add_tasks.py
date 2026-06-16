import csv
from datetime import date


def get_task_id():
    with open("data/tasks.csv", "r", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        ids = []

        for row in reader:
            ids.append(int(row["task_id"]))

        return max(ids, default=0) + 1


def add_tasks():

    task_name = input("Enter Task Name: ")
    category = input("Enter Category: ")
    priority = input("Enter Priority (High/Medium/Low): ")
    status = input("Enter Status: (Pending/Yet to Start/Inprogress/Completed): ")
    estimated_pomodoro = input("Enter Estimated Pomodoros: ")
    end_date = input("Enter end Date (yyyy-mm-dd): ")

    with open("data/tasks.csv", "a", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(
            [
                task_name,
                category,
                priority,
                status,
                estimated_pomodoro,
                end_date,
                date.today(),
                date.today()
                ]
            )


add_tasks()
print("Task Created or added succesfully")
