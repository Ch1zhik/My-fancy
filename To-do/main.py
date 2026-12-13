import tkinter as tk
from common_func import RoundButton

lpurple = "#c200fb"
purple = "#c200fb"
night = "#00120b"

root = tk.Tk()
root.title("To_do list")
root.geometry("950x500")
root.resizable(False, True)
root.configure(bg = night)

root.columnconfigure(0, weight=1)

st1 = tk.Frame(root, bg=night)
st1.grid(row=30, column=0, sticky="ew")

st1.columnconfigure(0, weight=1)
st1.columnconfigure(1, weight=1)
st1.columnconfigure(2, weight=3)
st1.columnconfigure(3, weight=1)
st1.columnconfigure(4, weight=2)

Add_b = RoundButton(st1, text="+", bg=purple, activebackground=lpurple, diameter=60, font=("Arial", 20))
Add_b.grid(row=0, column=3)

Add_e = tk.Entry(st1, bg=lpurple, width=20, font=("Arial", 25))
Add_e.grid(row=0, column=2)
root.mainloop()