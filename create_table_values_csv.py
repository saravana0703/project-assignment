import csv
import os

os.makedirs("data", exist_ok=True)

csv_files = {
    "tasks.csv": [
        "task_id",
        "task_name",
        "category",
        "priority",
        "estimated_pomodoros",
        "completed_pomodoros",
        "status",
        "deadline",
        "created_date"
    ],

    "pomodoro_history.csv": [
        "session_id",
        "task_id",
        "task_name",
        "start_time",
        "end_time",
        "duration_minutes",
        "date"
    ],

    "distractions.csv": [
        "distraction_id",
        "task_id",
        "task_name",
        "distraction_type",
        "distraction_minutes",
        "date"
    ],

    "goals.csv": [
        "goal_id",
        "goal_type",
        "target_value",
        "current_value",
        "start_date",
        "end_date",
        "status"
    ]
}

for filename, headers in csv_files.items():
    with open(f"data/{filename}", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

print("All CSV files created successfully!")