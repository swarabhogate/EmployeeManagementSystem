from tkinter import *
from tkinter import messagebox
from db_connection import get_connection

def open_employee_form():

    form = Toplevel()

    form.title("Add Employee")
    form.geometry("350x300")

    Label(form, text="Employee ID").pack()
    emp_id = Entry(form)
    emp_id.pack()

    Label(form, text="Name").pack()
    name = Entry(form)
    name.pack()

    Label(form, text="Department").pack()
    department = Entry(form)
    department.pack()

    Label(form, text="Designation").pack()
    designation = Entry(form)
    designation.pack()

    Label(form, text="Salary").pack()
    salary = Entry(form)
    salary.pack()

    def save_employee():

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO employee
        VALUES (%s,%s,%s,%s,%s)
        """

        data = (
            emp_id.get(),
            name.get(),
            department.get(),
            designation.get(),
            salary.get()
        )

        cursor.execute(sql, data)

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Employee Added Successfully"
        )

        form.destroy()

    Button(
        form,
        text="Save",
        command=save_employee
    ).pack(pady=10)