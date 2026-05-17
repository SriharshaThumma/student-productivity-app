import customtkinter as ctk
import json
import os

TASK_FILE = "tasks.json"


# ---------------- LOAD TASKS ----------------
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    return []


# ---------------- SAVE TASKS ----------------
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f)


def open_tasks():

    tasks = load_tasks()

    task_window = ctk.CTk()
    task_window.title("Task Manager")
    task_window.geometry("900x600")

    # Title
    title = ctk.CTkLabel(
        task_window,
        text="Task Manager",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=20)

    # Entry
    task_entry = ctk.CTkEntry(
        task_window,
        placeholder_text="Enter your task...",
        width=400
    )
    task_entry.pack(pady=10)

    # Task display
    task_box = ctk.CTkTextbox(task_window, width=500, height=300)
    task_box.pack(pady=20)

    # Show existing tasks
    def refresh_box():
        task_box.delete("1.0", "end")
        for t in tasks:
            task_box.insert("end", "• " + t + "\n")

    refresh_box()

    # Add task
    def add_task():
        task = task_entry.get()

        if task:
            tasks.append(task)
            save_tasks(tasks)
            refresh_box()
            task_entry.delete(0, "end")

    # Delete last task
    def delete_task():
        if tasks:
            tasks.pop()
            save_tasks(tasks)
            refresh_box()

    # Buttons
    add_btn = ctk.CTkButton(
        task_window,
        text="Add Task",
        command=add_task
    )
    add_btn.pack(pady=5)

    delete_btn = ctk.CTkButton(
        task_window,
        text="Delete Last Task",
        command=delete_task
    )
    delete_btn.pack(pady=5)

    task_window.mainloop()