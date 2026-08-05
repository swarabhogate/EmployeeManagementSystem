from tkinter import *
from ui.employee_form import open_employee_form
from ui.employee_list import view_employees

def open_dashboard():

    dashboard = Tk()
    dashboard.title("Dashboard")
    dashboard.geometry("400x300")

    Label(
        dashboard,
        text="Employee Management System",
        font=("Arial", 14)
    ).pack(pady=20)

    Button(
        dashboard,
        text="Add Employee",
        command=open_employee_form
    ).pack(pady=10)

    Button(
        dashboard,
        text="View Employees",
        command=view_employees
    ).pack(pady=10)

    # Button(
    #     dashboard,
    #     text="update employees"
    #     command=update_employees
    # )
    dashboard.mainloop()