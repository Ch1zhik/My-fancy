import tkinter as tk
import json
import os

FILE = "data.json"

def load():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)

def open_w():
    nw = tk.Tk()
    nw.title("Уточнения")
    nw.geometry("300x220")
    nw.resizable(False, False)
    nw.configure(bg = color['4'])
    for j in range(5):
        nw.rowconfigure(j, weight=1)
        nw.columnconfigure(j, weight=1)

    day=tk.Button(
        nw,
        text="На сутки",
        font=("arial", 11, "bold"),
        bg=color['1'],
        fg=color['5']
    )
    day.grid(row=3, column=1)

    mon=tk.Button(
        nw,
        text="На месяц",
        font=("arial", 11, "bold"),
        bg=color['1'],
        fg=color['5']
    )
    mon.grid(row=3, column=2)

    year=tk.Button(
        nw,
        text="На год",
        font=("arial", 11, "bold"),
        bg=color['1'],
        fg=color['5']
    )
    year.grid(row=3, column=3)

    vopros = tk.Label(
        nw,
        text="На сколько?",
        font=("arial night", 11, "bold"),
        bg = color['4'],
        fg = color['1']
    )
    vopros.grid(row=1, column=2, sticky="ew")


def add_todo():
    a = add_ent.get()
    if not a.strip():
        return
    else:
        open_w()



color = {
    '1': "#F2F2F2",
    '2': "#DAD9D4",
    '3': "#9D9C98",
    '4': "#E63D3A",
    '5': "#131313"
}

root = tk.Tk()
root.title("To_do list")
root.geometry("950x500")
root.resizable(False, True)
root.configure(bg = color['2'])
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=2)
root.columnconfigure(2, weight=3)
root.columnconfigure(3, weight=1)
root.rowconfigure(0, weight=1)
for i in range(1, 9):
    root.rowconfigure(i, weight=2)

label = tk.Label(
    root, 
    text="Начните уже новое дело !",
    font=("arial", 16, "bold"),
    bg=color['2'],
    fg=color['5']
).grid(row=1, column=1, sticky="w")

#Кнопка добавления нового дела
add_but = tk.Button(
    root,
    text="+", 
    font=("arial", 18, "bold"), 
    width=3,
    bg=color['5'],
    fg=color['1'],
    activebackground=color['3'],
    activeforeground=color['5'],
    command=add_todo
)
add_but.grid(row=1, column=2, sticky="e")

#Поле ввода
add_ent = tk.Entry(
    root,
    font=("arial", 22, "bold"),
    width=18,
    bg=color['4'],
    fg=color['5']
)
add_ent.grid(row=1, column=2, sticky="w")

root.mainloop()