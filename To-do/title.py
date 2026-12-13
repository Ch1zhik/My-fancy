import ctypes
import os
import sys
import tkinter as tk


def title_bar(root, title, color, text_color="white", icon=None):
    root.title(title)
    root.overrideredirect(True)

    bar = tk.Frame(root, bg=color)
    bar.grid(row=0, column=0, sticky="ew")

    tk.Button(bar, text="✕", command=root.destroy, bg=color, fg=text_color,
              activebackground="red", bd=0, width=4, pady=5).pack(side="right")

    label = tk.Label(bar, text=title, bg=color, fg=text_color, font=("Segoe UI Black", 11))
    label.place(relx=0.5, rely=0.5, anchor="center")
    draggable = [bar, label]

    if icon and os.path.exists(icon):
        image = tk.PhotoImage(file=icon)
        root.iconphoto(True, image)
        step = max(1, (max(image.width(), image.height()) + 79) // 80)
        small = image.subsample(step)
        picture = tk.Label(bar, image=small, bg=color)
        picture.images = (image, small)
        picture.pack(side="left", padx=6)
        draggable.append(picture)

    offset = [0, 0]

    def start_move(event):
        offset[0] = event.x_root - root.winfo_x()
        offset[1] = event.y_root - root.winfo_y()

    def move(event):
        root.geometry(f"+{event.x_root - offset[0]}+{event.y_root - offset[1]}")

    for widget in draggable:
        widget.bind("<ButtonPress-1>", start_move)
        widget.bind("<B1-Motion>", move)

    def show_in_taskbar():
        user32 = ctypes.windll.user32
        hwnd = user32.GetParent(root.winfo_id())
        style = user32.GetWindowLongW(hwnd, -20)
        user32.SetWindowLongW(hwnd, -20, (style & ~0x80) | 0x40000)
        root.withdraw()
        root.after(10, root.deiconify)

    if sys.platform == "win32":
        root.after(10, show_in_taskbar)