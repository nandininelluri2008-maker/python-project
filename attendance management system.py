from tkinter import *
from tkinter import ttk, messagebox

# Dictionary to store attendance
students = {}

# Add student
def add_student():
    name = name_entry.get()

    if name == "":
        messagebox.showwarning("Warning", "Enter student name!")
    else:
        students[name] = "Not Marked"
        update_table()
        name_entry.delete(0, END)

# Mark Present
def mark_present():
    selected = table.focus()

    if selected:
        values = table.item(selected, "values")
        students[values[0]] = "Present"
        update_table()

# Mark Absent
def mark_absent():
    selected = table.focus()

    if selected:
        values = table.item(selected, "values")
        students[values[0]] = "Absent"
        update_table()

# Update table
def update_table():
    for item in table.get_children():
        table.delete(item)

    for name, status in students.items():
        table.insert("", END, values=(name, status))

# Main Window
root = Tk()
root.title("Attendance Management System")
root.geometry("500x400")

# Label
Label(root, text="Student Name", font=("Arial", 12)).pack(pady=5)

# Entry
name_entry = Entry(root, width=30)
name_entry.pack(pady=5)

# Add Button
Button(root, text="Add Student", command=add_student).pack(pady=5)

# Table
table = ttk.Treeview(root, columns=("Name", "Status"), show="headings")
table.heading("Name", text="Student Name")
table.heading("Status", text="Attendance")
table.pack(pady=10, fill=BOTH, expand=True)

# Attendance Buttons
Button(root, text="Mark Present", command=mark_present).pack(pady=5)
Button(root, text="Mark Absent", command=mark_absent).pack(pady=5)

root.mainloop()