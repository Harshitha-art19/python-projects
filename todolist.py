from tkinter import *
from tkinter import messagebox

# Create main window
root = Tk()
root.title("To-Do List App")
root.geometry("400x450")
root.resizable(False, False)

tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected_task = listbox.get(listbox.curselection())
        tasks.remove(selected_task)
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def clear_all():
    if messagebox.askyesno("Confirm", "Delete all tasks?"):
        tasks.clear()
        update_listbox()

def update_listbox():
    listbox.delete(0, END)
    for task in tasks:
        listbox.insert(END, task)

# Widgets
Label(root, text="My To-Do List", font=("Arial", 18, "bold")).pack(pady=10)

frame = Frame(root)
frame.pack(pady=10)

task_entry = Entry(frame, width=25, font=('Arial', 14))
task_entry.pack(side=LEFT, padx=10)
Button(frame, text="Add", font=('Arial', 12), command=add_task).pack(side=LEFT)

listbox = Listbox(root, width=40, height=15, font=('Arial', 12), selectbackground="lightblue")
listbox.pack(pady=10)

Button(root, text="Delete Task", font=('Arial', 12), bg="lightcoral", command=delete_task).pack(pady=5)
Button(root, text="Clear All", font=('Arial', 12), bg="lightgray", command=clear_all).pack(pady=5)

root.mainloop()
