import customtkinter as ctk

time_left = 1500
running = False


def open_timer():

    timer_app = ctk.CTk()

    timer_app.title("Pomodoro Timer")
    timer_app.geometry("400x350")

    # ---------------- VARIABLES ----------------
    global time_left
    global running

    # ---------------- LABEL UPDATE ----------------
    def update_display():

        mins = time_left // 60
        secs = time_left % 60

        timer_label.configure(
            text=f"{mins:02}:{secs:02}"
        )

    # ---------------- TIMER ----------------
    def countdown():

        global time_left
        global running

        if running and time_left > 0:

            time_left -= 1

            update_display()

            timer_app.after(1000, countdown)

        elif time_left == 0:

            running = False

            timer_label.configure(text="TIME UP!")

    # ---------------- START ----------------
    def start_timer():

        global running

        if not running:

            running = True

            countdown()

    # ---------------- RESET ----------------
    def reset_timer():

        global time_left
        global running

        running = False

        time_left = 1500

        update_display()

    # ---------------- UI ----------------
    title = ctk.CTkLabel(
        timer_app,
        text="Pomodoro Study Timer",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=20)

    timer_label = ctk.CTkLabel(
        timer_app,
        text="25:00",
        font=("Arial", 50, "bold")
    )
    timer_label.pack(pady=30)

    start_btn = ctk.CTkButton(
        timer_app,
        text="Start Timer",
        command=start_timer,
        width=200
    )
    start_btn.pack(pady=10)

    reset_btn = ctk.CTkButton(
        timer_app,
        text="Reset Timer",
        command=reset_timer,
        width=200
    )
    reset_btn.pack(pady=10)

    timer_app.mainloop()