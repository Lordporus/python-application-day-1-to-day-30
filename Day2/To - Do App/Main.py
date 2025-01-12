import tkinter as tk
from tkinter import messagebox
from tkcalendar import Calendar
import json

# File to store tasks
TASKS_FILE = 'tasks.json'

# Load tasks from file
def load_tasks():
    try:
        with open(TASKS_FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Save tasks to file
def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file)

# Update the task listbox
def update_task_list():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, f"{task['task']} - {task['priority']} - {task['deadline']}")

# Add a task
def add_task():
    task_name = task_entry.get()
    priority = priority_var.get()
    deadline = calendar.get_date()

    if task_name:
        tasks.append({"task": task_name, "priority": priority, "deadline": deadline, "completed": False})
        save_tasks(tasks)
        update_task_list()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please enter a task name.")

# Toggle task completion
def toggle_task_completion():
    selected_task = task_listbox.curselection()
    if selected_task:
        task_index = selected_task[0]
        tasks[task_index]["completed"] = not tasks[task_index].get("completed", False)
        save_tasks(tasks)
        update_task_list()

# Search tasks
def search_tasks():
    search_term = search_entry.get().lower()
    filtered_tasks = [task for task in tasks if search_term in task["task"].lower()]
    task_listbox.delete(0, tk.END)
    for task in filtered_tasks:
        task_listbox.insert(tk.END, f"{task['task']} - {task['priority']} - {task['deadline']}")

# Sort tasks by priority
def sort_tasks():
    sorted_tasks = sorted(tasks, key=lambda x: x['priority'])
    save_tasks(sorted_tasks)
    update_task_list()

# Delete a task
def delete_task():
    selected_task = task_listbox.curselection()
    if selected_task:
        task_index = selected_task[0]
        del tasks[task_index]
        save_tasks(tasks)
        update_task_list()
    else:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

# Initialize Tkinter window
root = tk.Tk()
root.title("To-Do List Application")

# Task Entry and Buttons
task_label = tk.Label(root, text="Enter Task:")
task_label.pack(pady=5)

task_entry = tk.Entry(root, width=40)
task_entry.pack(pady=5)

priority_label = tk.Label(root, text="Priority:")
priority_label.pack(pady=5)

priority_var = tk.StringVar()
priority_var.set("Low")  # default value

priority_menu = tk.OptionMenu(root, priority_var, "High", "Medium", "Low")
priority_menu.pack(pady=5)

calendar_label = tk.Label(root, text="Select Deadline:")
calendar_label.pack(pady=5)

calendar = Calendar(root, selectmode="day", date_pattern="yyyy-mm-dd")
calendar.pack(pady=5)

add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.pack(pady=5)

search_label = tk.Label(root, text="Search Tasks:")
search_label.pack(pady=5)

search_entry = tk.Entry(root)
search_entry.pack(pady=5)

search_button = tk.Button(root, text="Search", command=search_tasks)
search_button.pack(pady=5)

sort_button = tk.Button(root, text="Sort by Priority", command=sort_tasks)
sort_button.pack(pady=5)

toggle_button = tk.Button(root, text="Toggle Completion", command=toggle_task_completion)
toggle_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", command=delete_task)
delete_button.pack(pady=5)

task_listbox = tk.Listbox(root, width=50, height=10)
task_listbox.pack(pady=10)

# Load tasks from file
tasks = load_tasks()

# Update the task list on startup
update_task_list()

# Start the Tkinter main loop
root.mainloop()
