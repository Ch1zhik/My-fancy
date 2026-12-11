import tkinter as tk

purple = "#c200fb"
night = "#00120b"

root = tk.Tk()
root.title("To_do list")
root.geometry("950x500")
root.resizable(False, True)
root.configure(bg = night)

st1 = tk.Frame(root)
st1.grid(row=30, sticky = "ew")

st1.columnconfigure(0, weight=1)
st1.columnconfigure(1, weight=1)
st1.columnconfigure(2, weight=1)
st1.columnconfigure(3, weight=1)
st1.columnconfigure(4, weight=1)
st1.columnconfigure(5, weight=1)

Add_b = tk.Button(st1,text="+", bg=purple)
Add_b.grid(column=2)

root.mainloop()