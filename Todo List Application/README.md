# Todo List Application ✅

A small desktop reminder app built with **Tkinter**. Add a task and a number of seconds; the list counts down, and when the time is up a pop-up reminds you of the task.

## 📌 What you'll learn
- Building a GUI with Tkinter: `Entry`, `Button`, `Listbox` and `messagebox`
- Event-driven programming (button clicks and the Enter key)
- Running code every second with `app.after()`
- Validating input and showing error dialogs

## 📌 Requirements
- Python 3.10+ (standard library only)
- Linux only: Tkinter may need `sudo apt install python3-tk`

## 📌 How to run
```bash
cd "Todo List Application"
python main.py
```

## 📌 How to use
1. Type the task in **Enter work to do**.
2. Type the time in seconds in **Enter time (seconds)**, e.g. `60`.
3. Click **Add task** (or press Enter). The task appears with a countdown, e.g. `[Drink water] Time left: 59 seconds`.
4. When it reaches zero, a "Time for : Drink water" pop-up appears and the task is removed.

## 📌 How it works
- Each task is stored as `[text, seconds_left]` in the `tasks` list.
- `real_time()` runs once a second using `app.after(1000, real_time)`. It reduces every countdown by one, removes finished tasks and shows their notifications.
- Tkinter isn't thread-safe, so the app uses `after()` instead of background threads to update the window.

## 📌 Ideas to extend
- Enter times in minutes or as a clock time (e.g. `18:30`)
- Save tasks to a JSON file so they survive a restart
- Add a button to delete the selected task
