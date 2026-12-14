import tkinter as tk
from common_func import RoundButton
import os
from title import title_bar

lpurple = "#c200fb"
purple = "#c200fb"
night = "#00120b"

root = tk.Tk()
root.title("To_do list")
root.geometry("950x500")
root.resizable(False, True)
root.configure(bg = night)

root.mainloop()