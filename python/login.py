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
