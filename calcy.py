import tkinter as tk
import math
from datetime import datetime

# =========================
# MAIN WINDOW
# =========================
root = tk.Tk()
root.title("Mini Calculator")
root.geometry("240x440")
root.configure(bg="black")
root.resizable(False, False)

# =========================
# HISTORY STORAGE
# =========================
history = []
history_visible = False

# =========================
# ENTRY BOX
# =========================
entry = tk.Entry(
    root,
    font=("Arial", 12),
    bg="white",
    fg="black",
    justify="right",
    bd=5
)

entry.pack(fill="both", padx=5, pady=5, ipady=8)

# =========================
# FUNCTIONS
# =========================
def add_history(expression, result):

    current_time = datetime.now().strftime("%H:%M:%S")

    text = f"{current_time}   {expression} = {result}\n"

    history.append(text)

    # Keep latest 24 entries
    if len(history) > 24:
        history.pop(0)

    update_history()

def update_history():

    history_box.delete("1.0", tk.END)

    for item in history:
        history_box.insert(tk.END, item)

def toggle_history():

    global history_visible

    if history_visible:
        history_frame.pack_forget()
        history_visible = False
    else:
        history_frame.pack(side=tk.BOTTOM, fill="x", padx=5, pady=5)
        history_visible = True

def button_click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():

    try:
        expression = entry.get()

        result = eval(expression)

        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))

        add_history(expression, result)

    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def scientific(func, name):

    try:
        value = float(entry.get())

        result = func(value)

        entry.delete(0, tk.END)
        entry.insert(tk.END, round(result, 4))

        add_history(f"{name}({value})", result)

    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# =========================
# KEYBOARD SUPPORT
# =========================
def key_press(event):

    if event.keysym == "Return":
        calculate()
        return "break"

    elif event.keysym == "BackSpace":
        return

    elif event.char in "0123456789+-*/().":
        return

    else:
        return "break"

entry.bind("<Key>", key_press)

    
# =========================
# BUTTON FRAME
# =========================
frame = tk.Frame(root, bg="black")
frame.pack()

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
]

# =========================
# NORMAL BUTTONS
# =========================
for row in buttons:

    row_frame = tk.Frame(frame, bg="black")
    row_frame.pack()

    for btn in row:

        command = lambda x=btn: button_click(x)

        if btn == "=":
            command = calculate

        b = tk.Button(
            row_frame,
            text=btn,
            width=6,
            height=2,
            font=("Arial", 10),
            bg="grey",
            fg="white",
            activebackground="white",
            activeforeground="black",
            bd=1,
            command=command
        )

        b.pack(side=tk.LEFT, padx=2, pady=2)

# =========================
# SCIENTIFIC BUTTONS
# =========================
sci_frame = tk.Frame(root, bg="black")
sci_frame.pack(pady=5)

scientific_buttons = [
    ("sin", math.sin),
    ("cos", math.cos),
    ("√", math.sqrt),
    ("x²", lambda x: x**2),
]

for text, func in scientific_buttons:

    tk.Button(
        sci_frame,
        text=text,
        width=7,
        height=2,
        font=("Arial", 9),
        bg="grey",
        fg="white",
        activebackground="white",
        activeforeground="black",
        command=lambda f=func, t=text: scientific(f, t)
    ).pack(side=tk.LEFT, padx=2)

# =========================
# CONTROL BUTTONS
# =========================
control_frame = tk.Frame(root, bg="black")
control_frame.pack(pady=5)

# Clear Button
tk.Button(
    control_frame,
    text="Clear",
    font=("Arial", 9),
    bg="white",
    fg="black",
    width=10,
    command=clear
).pack(side=tk.LEFT, padx=3)

# History Toggle Button
tk.Button(
    control_frame,
    text="History",
    font=("Arial", 9),
    bg="white",
    fg="black",
    width=10,
    command=toggle_history
).pack(side=tk.LEFT, padx=3)

# =========================
# HISTORY FRAME (BOTTOM)
# =========================
history_frame = tk.Frame(root, bg="black")

history_box = tk.Text(
    history_frame,
    height=8,
    font=("Arial", 8),
    bg="#222222",
    fg="white"
)

history_box.pack(fill="both")

# =========================
# RUN APP
# =========================
root.mainloop()