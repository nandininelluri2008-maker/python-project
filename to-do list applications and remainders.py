from tkinter import *
from tkinter import messagebox

# Create window
root = Tk()
root.title("To-Do List")
root.geometry("400x400")

# List to store tasks
tasks = []

# Function to add task
def add_task():
    task = task_entry.get()

    if task != "":
        tasks.append(task)
        listbox.insert(END, task)
        task_entry.delete(0, END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

# Function to delete selected task
def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        tasks.pop(selected)
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

# Function to clear all tasks
def clear_tasks():
    if messagebox.askyesno("Clear Tasks", "Delete all tasks?"):
        listbox.delete(0, END)
        tasks.clear()

# Entry widget
task_entry = Entry(root, width=30, font=("Arial", 12))
task_entry.pack(pady=10)

# Add button
Button(root, text="Add Task", command=add_task).pack(pady=5)

# Listbox
listbox = Listbox(root, width=40, height=10)
listbox.pack(pady=10)

# Delete button
Button(root, text="Delete Selected Task", command=delete_task).pack(pady=5)

# Clear button
Button(root, text="Clear All Tasks", command=clear_tasks).pack(pady=5)

root.mainloop()