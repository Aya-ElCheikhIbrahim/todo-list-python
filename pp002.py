import tkinter as tk

window = tk.Tk()
window.title("To-Do App")
window.geometry("500x450")

tasks = []  # store tasks, completed tasks start with "✔ "

# ---------- Pages ----------
homePage = tk.Frame(window)
allTasksPage = tk.Frame(window)
completedPage = tk.Frame(window)
remainingPage = tk.Frame(window)
addTaskPage = tk.Frame(window)

# Show home page initially
homePage.pack(fill="both", expand=True)

# ---------- Functions ----------
def show_home():
    for page in [allTasksPage, completedPage, remainingPage, addTaskPage]:
        page.pack_forget()
    homePage.pack(fill="both", expand=True)

def show_all_tasks():
    homePage.pack_forget()
    allTasksPage.pack(fill="both", expand=True)
    refresh_all_tasks()

def show_completed_tasks():
    allTasksPage.pack_forget()
    remainingPage.pack_forget()
    addTaskPage.pack_forget()
    completedPage.pack(fill="both", expand=True)
    completedListbox.delete(0, tk.END)
    for task in tasks:
        if task.startswith("✔ "):
            completedListbox.insert(tk.END, task)

def show_remaining_tasks():
    allTasksPage.pack_forget()
    completedPage.pack_forget()
    addTaskPage.pack_forget()
    remainingPage.pack(fill="both", expand=True)
    remainingListbox.delete(0, tk.END)
    for task in tasks:
        if not task.startswith("✔ "):
            remainingListbox.insert(tk.END, task)

def show_add_task():
    homePage.pack_forget()
    allTasksPage.pack_forget()
    addTaskPage.pack(fill="both", expand=True)
    newTaskEntry.delete(0, tk.END)

# ---------- Task Operations ----------
def add_task():
    task = newTaskEntry.get()
    if task:
        tasks.append(task)
        newTaskEntry.delete(0, tk.END)

def refresh_all_tasks():
    allTasksListbox.delete(0, tk.END)
    for task in tasks:
        allTasksListbox.insert(tk.END, task)

def delete_selected_task():
    try:
        selected = allTasksListbox.curselection()[0]
        tasks.pop(selected)
        refresh_all_tasks()
    except IndexError:
        pass

def complete_selected_task():
    try:
        selected = allTasksListbox.curselection()[0]
        task = tasks[selected]
        if not task.startswith("✔ "):
            tasks[selected] = "✔ " + task
        refresh_all_tasks()
    except IndexError:
        pass

# ---------- Home Page ----------
tk.Label(homePage, text="Welcome to our To-Do App!", font=("Times new roman", 18, "bold")).pack(pady=20)
tk.Label(homePage, text="What would you like to do?", font=("Times new roman", 12)).pack(pady=20)
tk.Button(homePage, text="Go to All Tasks", width=20, command=show_all_tasks).pack(pady=5)
tk.Button(homePage, text="Add a New Task", width=20, command=show_add_task).pack(pady=5)

# ---------- Page 1: All Tasks ----------
tk.Label(allTasksPage, text="All Tasks", font=("Times new roman", 16, "bold")).pack(pady=10)

allTasksListbox = tk.Listbox(allTasksPage, width=40, height=12)
allTasksListbox.pack(pady=5)

# Buttons for Completed/Remaining pages ON PAGE 1
btn_frame_top = tk.Frame(allTasksPage)
btn_frame_top.pack(pady=5)
completed_btn = tk.Button(btn_frame_top, text="My Completed", width=15, command=show_completed_tasks)
completed_btn.pack(side=tk.LEFT, padx=5)
remaining_btn = tk.Button(btn_frame_top, text="My Remaining", width=15, command=show_remaining_tasks)
remaining_btn.pack(side=tk.LEFT, padx=5)

# Buttons acting on selected task
btn_frame_bottom = tk.Frame(allTasksPage)
btn_frame_bottom.pack(pady=5)
complete_btn = tk.Button(btn_frame_bottom, text="Complete ✔", width=15, command=complete_selected_task)
complete_btn.pack(side=tk.LEFT, padx=5)
delete_btn = tk.Button(btn_frame_bottom, text="Delete ❌", width=15, command=delete_selected_task)
delete_btn.pack(side=tk.LEFT, padx=5)

tk.Button(allTasksPage, text="home", command=show_home).pack(pady=10)

# ---------- Page 2: Completed Tasks ----------
tk.Label(completedPage, text="Completed Tasks", font=("Times new roman", 16, "bold")).pack(pady=10)
completedListbox = tk.Listbox(completedPage, width=40, height=15)
completedListbox.pack(pady=10)
tk.Button(completedPage, text="home", command=show_home).pack(pady=10)

# ---------- Page 3: Remaining Tasks ----------
tk.Label(remainingPage, text="Remaining Tasks", font=("Times new roman", 16, "bold")).pack(pady=10)
remainingListbox = tk.Listbox(remainingPage, width=40, height=15)
remainingListbox.pack(pady=10)
tk.Button(remainingPage, text="home", command=show_home).pack(pady=10)

# ---------- Page 4: Add New Task ----------
tk.Label(addTaskPage, text="Add a New Task", font=("Times new roman", 16, "bold")).pack(pady=10)
newTaskEntry = tk.Entry(addTaskPage, width=30)
newTaskEntry.pack(pady=10)
tk.Button(addTaskPage, text="Add Task", command=add_task).pack(pady=5)
tk.Button(addTaskPage, text="home", command=show_home).pack(pady=10)

window.mainloop()