import sqlite3
import tkinter as tk
from tkinter import messagebox

conn = sqlite3.connect("teacher.db")
cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        password TEXT
    )
    """
)
conn.commit()
print("Successful")

root = tk.Tk()
root.geometry("500x400")
root.title("Registration")

registration_frame = tk.Frame(root)

name_var = tk.StringVar()
age_var = tk.StringVar()
password_var = tk.StringVar()


def register():
    name = name_var.get().strip()
    age = age_var.get().strip()
    password = password_var.get()

    if not name or not age or not password:
        messagebox.showerror("Error", "All fields are required!")
        return

    if not age.isdigit():
        messagebox.showerror("Error", "Age must be a number!")
        return

    try:
        cursor.execute(
            "INSERT INTO users (name, age, password) VALUES (?, ?, ?)",
            (name, int(age), password),
        )
        conn.commit()
        messagebox.showinfo("Success", "User registered successfully!")
        name_var.set("")
        age_var.set("")
        password_var.set("")
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Failed to register user: {e}")


def on_close():
    conn.close()
    root.destroy()


tk.Label(registration_frame, text="Name:").pack()
tk.Entry(registration_frame, textvariable=name_var).pack()

tk.Label(registration_frame, text="Age:").pack()
tk.Entry(registration_frame, textvariable=age_var).pack()

tk.Label(registration_frame, text="Password:").pack()
tk.Entry(registration_frame, textvariable=password_var, show="*").pack()

tk.Button(registration_frame, text="Submit", command=register).pack()

registration_frame.pack()

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()