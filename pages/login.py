import customtkinter as ctk
import json
import os
from pages import dashboard

# ---------------- FILE ----------------
USER_FILE = "users.json"

# ---------------- LOAD USERS ----------------
def load_users():

    if os.path.exists(USER_FILE):

        with open(USER_FILE, "r") as f:
            return json.load(f)

    return {}

# ---------------- SAVE USERS ----------------
def save_users(users):

    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)

# ---------------- LOGIN WINDOW ----------------
def open_login():

    users = load_users()

    app = ctk.CTk()

    app.title("Login System")
    app.geometry("500x500")

    # ---------------- TITLE ----------------
    title = ctk.CTkLabel(
        app,
        text="🔐 Student Productivity App",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=30)

    # ---------------- USERNAME ----------------
    username_entry = ctk.CTkEntry(
        app,
        placeholder_text="Username",
        width=250,
        height=40
    )
    username_entry.pack(pady=10)

    # ---------------- PASSWORD ----------------
    password_entry = ctk.CTkEntry(
        app,
        placeholder_text="Password",
        show="*",
        width=250,
        height=40
    )
    password_entry.pack(pady=10)

    # ---------------- STATUS LABEL ----------------
    status_label = ctk.CTkLabel(
        app,
        text="",
        font=("Arial", 14, "bold")
    )
    status_label.pack(pady=10)

    # ---------------- LOGIN FUNCTION ----------------
    def login():

        username = username_entry.get()
        password = password_entry.get()

        if username in users and users[username] == password:

            status_label.configure(
                text="✅ Login Successful",
                text_color="green"
            )

            app.destroy()

            dashboard.open_dashboard(username)

        else:

            status_label.configure(
                text="❌ Invalid Username or Password",
                text_color="red"
            )

    # ---------------- REGISTER FUNCTION ----------------
    def register():

        username = username_entry.get()
        password = password_entry.get()

        if username == "" or password == "":

            status_label.configure(
                text="❌ Fill all fields",
                text_color="red"
            )

            return

        if username in users:

            status_label.configure(
                text="❌ Username already exists",
                text_color="red"
            )

        else:

            users[username] = password

            save_users(users)

            status_label.configure(
                text="✅ Registration Successful",
                text_color="green"
            )

    # ---------------- LOGIN BUTTON ----------------
    login_btn = ctk.CTkButton(
        app,
        text="Login",
        command=login,
        width=200,
        height=40
    )
    login_btn.pack(pady=10)

    # ---------------- REGISTER BUTTON ----------------
    register_btn = ctk.CTkButton(
        app,
        text="Register",
        command=register,
        width=200,
        height=40,
        fg_color="green"
    )
    register_btn.pack(pady=10)

    # ---------------- RUN ----------------
    app.mainloop()