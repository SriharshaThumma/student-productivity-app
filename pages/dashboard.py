import customtkinter as ctk
import json
import os
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# ---------------- THEME ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- FILE ----------------
FILE = "tasks.json"

# ---------------- LOAD TASKS ----------------
def load_tasks(username):

    if os.path.exists(FILE):

        with open(FILE, "r") as f:

            data = json.load(f)

            return data.get(username, [])

    return []

# ---------------- SAVE TASKS ----------------
def save_tasks(username, tasks):

    data = {}

    if os.path.exists(FILE):

        with open(FILE, "r") as f:

            data = json.load(f)

    data[username] = tasks

    with open(FILE, "w") as f:

        json.dump(data, f, indent=4)

# ---------------- DASHBOARD ----------------
def open_dashboard(username):

    app = ctk.CTkToplevel()

    app.title(f"{username}'s Dashboard")
    app.geometry("1350x750")

    tasks = load_tasks(username)

    # ---------------- TIMER ----------------
    time_left = 0
    timer_running = False

    def update_timer():

        nonlocal time_left

        if not timer_running:
            return

        if time_left > 0:

            mins = time_left // 60
            secs = time_left % 60

            timer_label.configure(
                text=f"{mins:02}:{secs:02}"
            )

            time_left -= 1

            app.after(1000, update_timer)

    def start_timer():

        nonlocal timer_running
        nonlocal time_left

        try:

            minutes = int(timer_entry.get())

            if minutes <= 0:
                return

            time_left = minutes * 60

            timer_running = True

            update_timer()

        except:

            status_label.configure(
                text="❌ Enter valid minutes",
                text_color="red"
            )

    def reset_timer():

        nonlocal time_left
        nonlocal timer_running

        timer_running = False
        time_left = 0

        timer_label.configure(text="00:00")

    # ---------------- MODE TOGGLE ----------------
    current_mode = "dark"

    def toggle_mode():

        nonlocal current_mode

        if current_mode == "dark":

            ctk.set_appearance_mode("light")

            current_mode = "light"

            mode_btn.configure(text="🌙 Dark Mode")

        else:

            ctk.set_appearance_mode("dark")

            current_mode = "dark"

            mode_btn.configure(text="☀ Light Mode")

    # ---------------- REFRESH TASKS ----------------
    def refresh_tasks():

        task_box.delete("1.0", "end")

        completed = 0
        pending = 0

        for i, task in enumerate(tasks):

            status = "✅ COMPLETED" if task["done"] else "❌ PENDING"

            if task["done"]:
                completed += 1
            else:
                pending += 1

            task_box.insert(
                "end",
                f"{i+1}. {task['task']} | {status}\n\n"
            )

        if pending > 0:

            status_label.configure(
                text=f"⚠ You have {pending} pending tasks",
                text_color="orange"
            )

        else:

            status_label.configure(
                text="🎉 All tasks completed",
                text_color="green"
            )

        update_graph(completed, pending)

    # ---------------- ADD TASK ----------------
    def add_task():

        task = task_entry.get()

        if task:

            tasks.append({
                "task": task,
                "done": False
            })

            save_tasks(username, tasks)

            task_entry.delete(0, "end")

            refresh_tasks()

    # ---------------- DELETE TASK ----------------
    def delete_task():

        try:

            index = int(delete_entry.get()) - 1

            if 0 <= index < len(tasks):

                tasks.pop(index)

                save_tasks(username, tasks)

                refresh_tasks()

                delete_entry.delete(0, "end")

                status_label.configure(
                    text="🗑 Task Deleted",
                    text_color="green"
                )

            else:

                status_label.configure(
                    text="❌ Task does not exist",
                    text_color="red"
                )

        except:

            status_label.configure(
                text="❌ Enter valid number",
                text_color="red"
            )

    # ---------------- COMPLETE TASK ----------------
    def complete_task():

        try:

            index = int(complete_entry.get()) - 1

            if 0 <= index < len(tasks):

                tasks[index]["done"] = True

                save_tasks(username, tasks)

                refresh_tasks()

                complete_entry.delete(0, "end")

                status_label.configure(
                    text="✅ Task Completed",
                    text_color="green"
                )

            else:

                status_label.configure(
                    text="❌ Task does not exist",
                    text_color="red"
                )

        except:

            status_label.configure(
                text="❌ Enter valid number",
                text_color="red"
            )

    # ---------------- GRAPH ----------------
    def update_graph(completed, pending):

        ax.clear()

        labels = ["Completed", "Pending"]
        values = [completed, pending]

        ax.bar(labels, values)

        ax.set_title("Task Progress")

        canvas.draw()

    # ---------------- LEFT FRAME ----------------
    left_frame = ctk.CTkFrame(
        app,
        width=260,
        corner_radius=15
    )
    left_frame.pack(
        side="left",
        fill="y",
        padx=15,
        pady=15
    )

    title = ctk.CTkLabel(
        left_frame,
        text=f"👋 Welcome {username}",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=15)

    mode_btn = ctk.CTkButton(
        left_frame,
        text="☀ Light Mode",
        command=toggle_mode,
        width=200,
        height=40
    )
    mode_btn.pack(pady=5)

    task_entry = ctk.CTkEntry(
        left_frame,
        placeholder_text="Enter your task...",
        width=220,
        height=40
    )
    task_entry.pack(pady=5)

    add_btn = ctk.CTkButton(
        left_frame,
        text="➕ Add Task",
        command=add_task,
        width=200,
        height=40
    )
    add_btn.pack(pady=5)

    delete_entry = ctk.CTkEntry(
        left_frame,
        placeholder_text="Task number to delete",
        width=220,
        height=40
    )
    delete_entry.pack(pady=5)

    delete_btn = ctk.CTkButton(
        left_frame,
        text="🗑 Delete Task",
        command=delete_task,
        fg_color="red",
        width=200,
        height=40
    )
    delete_btn.pack(pady=5)

    complete_entry = ctk.CTkEntry(
        left_frame,
        placeholder_text="Task number to complete",
        width=220,
        height=40
    )
    complete_entry.pack(pady=5)

    complete_btn = ctk.CTkButton(
        left_frame,
        text="✅ Mark Completed",
        command=complete_task,
        fg_color="green",
        width=200,
        height=40
    )
    complete_btn.pack(pady=5)

    # ---------------- STATUS LABEL ----------------
    status_label = ctk.CTkLabel(
        left_frame,
        text="",
        font=("Arial", 14, "bold")
    )
    status_label.pack(pady=8)

    # ---------------- TIMER ----------------
    timer_title = ctk.CTkLabel(
        left_frame,
        text="⏰ Pomodoro Timer",
        font=("Arial", 22, "bold")
    )
    timer_title.pack(pady=10)

    timer_entry = ctk.CTkEntry(
        left_frame,
        placeholder_text="Enter minutes",
        width=220,
        height=40
    )
    timer_entry.pack(pady=5)

    timer_label = ctk.CTkLabel(
        left_frame,
        text="00:00",
        font=("Arial", 34, "bold")
    )
    timer_label.pack(pady=8)

    start_btn = ctk.CTkButton(
        left_frame,
        text="▶ Start",
        command=start_timer,
        width=200,
        height=40
    )
    start_btn.pack(pady=5)

    reset_btn = ctk.CTkButton(
        left_frame,
        text="🔄 Reset",
        command=reset_timer,
        width=200,
        height=40
    )
    reset_btn.pack(pady=5)

    # ---------------- RIGHT FRAME ----------------
    right_frame = ctk.CTkFrame(
        app,
        corner_radius=15
    )
    right_frame.pack(
        side="right",
        expand=True,
        fill="both",
        padx=15,
        pady=15
    )

    task_title = ctk.CTkLabel(
        right_frame,
        text="📝 Your Tasks",
        font=("Arial", 28, "bold")
    )
    task_title.pack(pady=15)

    task_box = ctk.CTkTextbox(
        right_frame,
        width=700,
        height=320,
        font=("Arial", 18),
        corner_radius=15
    )
    task_box.pack(pady=15)

    # ---------------- GRAPH ----------------
    fig, ax = plt.subplots(figsize=(4, 2.5))

    canvas = FigureCanvasTkAgg(fig, master=right_frame)

    canvas.get_tk_widget().pack(
        pady=10,
        anchor="center"
    )

    # ---------------- LOAD ----------------
    refresh_tasks()

    