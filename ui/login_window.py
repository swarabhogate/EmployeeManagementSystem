from tkinter import *
from ui.dashboard import open_dashboard

def login_window():

    root = Tk()
    root.title("Login")
    root.geometry("300x200")

    Label(root, text="Username").pack(pady=5)
    username = Entry(root)
    username.pack()

    Label(root, text="Password").pack(pady=5)
    password = Entry(root, show="*")
    password.pack()

    def login():
        if username.get() == "admin" and password.get() == "admin":
            root.destroy()
            open_dashboard()

    Button(root, text="Login", command=login).pack(pady=20)

    root.mainloop()