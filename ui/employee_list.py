from tkinter import *
from tkinter import ttk, messagebox
from db_connection import get_connection


def delete_employee(emp_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employee WHERE emp_id = %s",
        (emp_id,)
    )

    conn.commit()
    conn.close()


def view_employees():

    window = Toplevel()
    window.title("Employee List")
    window.geometry("700x400")

    # Treeview
    tree = ttk.Treeview(
        window,
        columns=(1, 2, 3, 4, 5),
        show="headings"
    )

    tree.heading(1, text="ID")
    tree.heading(2, text="Name")
    tree.heading(3, text="Department")
    tree.heading(4, text="Designation")
    tree.heading(5, text="Salary")

    tree.column(1, width=80)
    tree.column(2, width=150)
    tree.column(3, width=120)
    tree.column(4, width=120)
    tree.column(5, width=120)

    tree.pack(fill=BOTH, expand=True)

    # Load employees from database
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employee")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", END, values=row)

    conn.close()

    # Delete selected employee
    def delete_selected():

        selected = tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select an employee."
            )
            return

        values = tree.item(selected[0])["values"]
        emp_id = values[0]

        result = messagebox.askyesno(
            "Confirm Delete",
            f"Delete Employee ID {emp_id}?"
        )

        if result:
            delete_employee(emp_id)
            tree.delete(selected[0])

            messagebox.showinfo(
                "Success",
                "Employee Deleted Successfully"
            )

    Button(
        window,
        text="Delete Selected Employee",
        command=delete_selected
    ).pack(pady=10)