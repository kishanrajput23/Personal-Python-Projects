import tkinter
from tkinter import messagebox

# Each task is [text, seconds left]
tasks = []


def get_entry(event=None):
    text = todo.get().strip()
    try:
        seconds = int(time.get())
    except ValueError:
        messagebox.showerror("Invalid time", "Please enter the time in seconds as a whole number.")
        return
    if not text or seconds <= 0:
        messagebox.showerror("Invalid task", "Please enter a task and a time greater than 0 seconds.")
        return
    todo.delete(0, tkinter.END)
    time.delete(0, tkinter.END)
    todo.focus_set()
    tasks.append([text, seconds])
    update_list()


def update_list():
    todolist.delete(0, "end")
    for task in tasks:
        todolist.insert("end", "[" + task[0] + "] Time left: " + str(task[1]) + " seconds")


def time_passed(task):
    messagebox.showinfo("Notification", "Time for : " + task)


def real_time():
    """Runs every second on the Tkinter main loop (Tkinter isn't thread-safe, so no threads are used)."""
    due = []
    for task in tasks:
        task[1] -= 1
        if task[1] <= 0:
            due.append(task)
    for task in due:
        tasks.remove(task)
    update_list()
    for task in due:
        time_passed(task[0])
    app.after(1000, real_time)


if __name__ == '__main__':
    # application
    app = tkinter.Tk()
    app.geometry("480x680")
    app.title("Todolist Reminder")
    app.rowconfigure(0, weight=1)

    # window
    frame = tkinter.Frame(app)
    frame.pack()

    # widgets
    label = tkinter.Label(app, text="Enter work to do:",
                          wraplength=200,
                          justify=tkinter.LEFT)
    label_hour = tkinter.Label(app, text="Enter time (seconds)",
                               wraplength=200,
                               justify=tkinter.LEFT)
    todo = tkinter.Entry(app, width=30)
    time = tkinter.Entry(app, width=15)
    send = tkinter.Button(app, text='Add task', fg="#ffffff", bg='#6186AC', height=3, width=30, command=get_entry)
    quit = tkinter.Button(app, text='Exit', fg="#ffffff", bg='#EB6464', height=3, width=30, command=app.destroy)
    todolist = tkinter.Listbox(app)

    # binding
    app.bind('<Return>', get_entry)

    # widgets placement
    label.place(x=0, y=10, width=200, height=25)
    label_hour.place(x=235, y=10, width=200, height=25)
    todo.place(x=62, y=30, width=200, height=25)
    time.place(x=275, y=30, width=50, height=25)
    send.place(x=62, y=60, width=50, height=25)
    quit.place(x=302, y=60, width=50, height=25)
    todolist.place(x=60, y=100, width=300, height=300)

    app.after(1000, real_time)
    app.mainloop()
