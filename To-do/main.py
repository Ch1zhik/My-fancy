import tkinter as tk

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
    activeforeground=color['5']
).grid(row=1, column=2, sticky="e")

#Поле ввода
add_ent = tk.Entry(
    root,
    font=("arial", 22, "bold"),
    width=18,
    bg=color['4'],
    fg=color['5']
).grid(row=1, column=2, sticky="w")

root.mainloop()