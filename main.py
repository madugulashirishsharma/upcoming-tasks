import tkinter as tk
from tkinter import messagebox
from tkcalendar import DateEntry
import pandas as pd
from datetime import datetime

# Main window
window = tk.Tk()
window.geometry("750x450")
window.title("Upcoming Tasks")

# DataFrame
df = pd.DataFrame(columns=['S.No', 'Name', 'Date', 'Time'])

# Track shown reminders
shown_tasks = set()


# ---------------------------
# Helper Functions
# ---------------------------

def refresh_display():
    txtCreatedTasks.delete("1.0", "end")
    if not df.empty:
        txtCreatedTasks.insert("end", df.to_string(index=False))


def add_task():
    try:
        sno = txtDelTask.get("1.0", "end-1c").strip()
        name = txtTaskName.get("1.0", "end-1c").strip()
        date = txtTaskDate.get_date()
        time = txtTaskTime.get("1.0", "end-1c").strip()

        if not sno or not name or not time:
            messagebox.showerror("Error Shirish", "All fields are required")
            return

        # Add row
        global df
        df.loc[len(df)] = [sno, name, date, time]

        refresh_display()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def delete_task():
    global df
    sno = txtDelTask.get("1.0", "end-1c").strip()

    if sno == "":
        return

    df = df[df['S.No'] != sno]
    if df[df['S.No'] == sno]:
        messagebox.showerror("Error","No Task Found")
    refresh_display()


def show_reminder(row):
    new_win = tk.Toplevel(window)
    new_win.geometry("300x150")
    new_win.title("Reminder")

    msg = f"{row['Name']} at {row['Time']}"

    lbl = tk.Label(new_win, text=msg)
    lbl.pack(pady=20)

    btn = tk.Button(new_win, text="OK", command=new_win.destroy)
    btn.pack()


def check_tasks():
    now_time = datetime.now().strftime('%H:%M:%S')

    for index, row in df.iterrows():
        task_time = row['Time'] + ":00"

        if task_time == now_time and row['S.No'] not in shown_tasks:
            shown_tasks.add(row['S.No'])
            show_reminder(row)

    # Check again every second
    window.after(1000, check_tasks)


def exit_app():
    window.destroy()


# ---------------------------
# UI Elements
# ---------------------------

# Task Name
tk.Label(window, text='Enter Task Name').place(x=20, y=0)
txtTaskName = tk.Text(window, height=1, width=30)
txtTaskName.place(x=20, y=25)
#tk.Text(window, height=1, width=30).place(x=20,y=25)


# Task Date
tk.Label(window, text='Enter Task Date').place(x=550, y=0)
txtTaskDate = DateEntry(window, selectmode='day')
txtTaskDate.place(x=550, y=25)

# Task Time
tk.Label(window, text='Enter Time (HH:MM)').place(x=550, y=60)
txtTaskTime = tk.Text(window, height=1, width=20)
txtTaskTime.place(x=550, y=95)

# Created Tasks
tk.Label(window, text='Created Tasks').place(x=20, y=60)
txtCreatedTasks = tk.Text(window, height=15, width=50)
txtCreatedTasks.place(x=20, y=95)

# Task Number (S.No)
tk.Label(window, text='Task Number').place(x=550, y=125)
txtDelTask = tk.Text(window, height=1, width=5)
txtDelTask.place(x=550, y=155)

# Buttons
tk.Button(window, text="Submit", width=10, command=add_task).place(x=650, y=130)
tk.Button(window, text="Delete", width=10, command=delete_task).place(x=650, y=180)
tk.Button(window, text="Exit", width=10, command=exit_app).place(x=650, y=230)

# Start checking tasks
window.after(1000, check_tasks)

# Run app
window.mainloop()