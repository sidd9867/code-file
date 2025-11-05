import tkinter as tk
from tkinter import messagebox, simpledialog
import os

FILENAME = "students.txt"

# -------------------- LOGIN SYSTEM --------------------

def login():
    USERNAME = "admin"
    PASSWORD = "1234"

    for attempt in range(3):
        username = simpledialog.askstring("Login", "Enter Username:")
        password = simpledialog.askstring("Login", "Enter Password:")

        if username == USERNAME and password == PASSWORD:
            messagebox.showinfo("Login Successful", "Welcome to the School Management System")
            return True
        else:
            messagebox.showerror("Login Failed", "Invalid credentials. Try again.")
    messagebox.showerror("Access Denied", "Too many failed attempts.")
    root.destroy()
    return False

# -------------------- CORE FUNCTIONS --------------------

def add_student():
    name = entry_name.get()
    roll = entry_roll.get()
    class_ = entry_class.get()
    section = entry_section.get()
    stream = entry_stream.get()
    maths = entry_maths.get()
    science = entry_science.get()
    english = entry_english.get()
    hindi = entry_hindi.get()
    computer = entry_computer.get()

    if not all([name, roll, class_, section, stream, maths, science, english, hindi, computer]):
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    with open(FILENAME, "a") as f:
        f.write(f"{roll},{name},{class_},{section},{stream},{maths},{science},{english},{hindi},{computer}\n")

    messagebox.showinfo("Success", "Student added successfully!")
    for entry in [entry_name, entry_roll, entry_class, entry_section, entry_stream,
                  entry_maths, entry_science, entry_english, entry_hindi, entry_computer]:
        entry.delete(0, tk.END)

def view_students():
    if not os.path.exists(FILENAME):
        messagebox.showinfo("Info", "No student records found.")
        return

    with open(FILENAME, "r") as f:
        data = f.readlines()

    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, "Roll\tName\tClass\tSec\tStream\tMath\tSci\tEng\tHin\tComp\n")
    text_output.insert(tk.END, "-"*80 + "\n")

    for line in data:
        fields = line.strip().split(",")
        text_output.insert(tk.END, "\t".join(fields) + "\n")

def search_student():
    roll = simpledialog.askstring("Search Student", "Enter Roll Number:")
    if not roll:
        return

    found = False
    with open(FILENAME, "r") as f:
        for line in f:
            fields = line.strip().split(",")
            if fields[0] == roll:
                info = f"Roll: {fields[0]}\nName: {fields[1]}\nClass: {fields[2]} {fields[3]} ({fields[4]})\n"
                info += f"Maths: {fields[5]}, Science: {fields[6]}, English: {fields[7]}, Hindi: {fields[8]}, Computer: {fields[9]}"
                messagebox.showinfo("Student Found", info)
                found = True
                break
    if not found:
        messagebox.showerror("Not Found", "Student not found.")

def delete_student():
    roll = simpledialog.askstring("Delete Student", "Enter Roll Number:")
    if not roll:
        return

    found = False
    with open(FILENAME, "r") as f:
        lines = f.readlines()

    with open(FILENAME, "w") as f:
        for line in lines:
            if not line.startswith(roll + ","):
                f.write(line)
            else:
                found = True

    if found:
        messagebox.showinfo("Deleted", "Student deleted successfully.")
    else:
        messagebox.showerror("Not Found", "Student not found.")

def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "F"

