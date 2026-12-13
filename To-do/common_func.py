import tkinter as tk


class RoundButton(tk.Canvas):
    _ALIASES = {"background": "bg", "foreground": "fg", "bd": "borderwidth"}

    def __init__(self, master=None, cnf=None, **kw):
        # настройки кнопки (всё остальное уходит в Canvas)
        self._opts = {
            "text": "", "textvariable": None, "command": None,
            "diameter": 0,  # 0 = подобрать по размеру текста
            "bg": "#e0e0e0", "fg": "black",
            "activebackground": "#cccccc", "activeforeground": "black",
            "disabledforeground": "#8a8a8a",
            "outline": "#707070", "borderwidth": 1,
            "font": "TkDefaultFont", "padx": 12, "state": "normal",
        }
        self._hover = self._pressed = False
        self._trace = None

        super().__init__(master, highlightthickness=0, bd=0, takefocus=1)

        try:
            super().configure(bg=self.master.cget("bg"))
        except tk.TclError:
            pass

        tags = self.bindtags()
        self.bindtags((tags[0], "RoundButton") + tags[1:])
        for event, method in (
            ("<Motion>", "_on_motion"), ("<Leave>", "_on_leave"),
            ("<ButtonPress-1>", "_on_press"),
            ("<ButtonRelease-1>", "_on_release"),
            ("<KeyRelease-space>", "_on_space"),
            ("<FocusIn>", "_on_redraw"), ("<FocusOut>", "_on_redraw"),
            ("<Configure>", "_on_redraw"),
        ):
            self.bind_class("RoundButton", event,
                            lambda e, m=method: getattr(e.widget, m)(e))

        self.configure(cnf, **kw)
        self._redraw()

    def configure(self, cnf=None, **kw):
        if isinstance(cnf, str):
            key = self._ALIASES.get(cnf, cnf)
            if key in self._opts:
                return (key, key, key, "", self._opts[key])
            return super().configure(cnf)

        kw = {**(cnf or {}), **kw}
        if not kw:
            return super().configure()

        canvas_opts = {}
        for key, value in kw.items():
            key = self._ALIASES.get(key, key)
            if key == "textvariable":
                self._set_variable(value)
            elif key in self._opts:
                self._opts[key] = value
            else:
                canvas_opts[key] = value

        if canvas_opts:
            super().configure(**canvas_opts)
        self._redraw()

    config = configure

    def cget(self, key):
        key = self._ALIASES.get(key, key)
        if key in self._opts:
            return self._opts[key]
        return super().cget(key)

    __getitem__ = cget

    def invoke(self):
        if self._opts["state"] != "disabled" and self._opts["command"]:
            return self._opts["command"]()

    def destroy(self):
        self._set_variable(None)
        super().destroy()

    # ---------- внутренняя часть ----------
    def _set_variable(self, var):
        if self._trace:
            self._opts["textvariable"].trace_remove("write", self._trace)
            self._trace = None
        self._opts["textvariable"] = var
        if var is not None:
            self._trace = var.trace_add("write", lambda *_: self._redraw())

    def _redraw(self):
        o = self._opts
        self.delete("all")

        disabled = o["state"] == "disabled"
        active = not disabled and (self._hover or o["state"] == "active")
        fill = o["activebackground"] if active else o["bg"]
        color = (o["disabledforeground"] if disabled
                 else o["activeforeground"] if active else o["fg"])
        text = o["textvariable"].get() if o["textvariable"] else o["text"]

        label = self.create_text(0, 0, text=text, font=o["font"],
                                 fill=color, justify="center")
        x1, y1, x2, y2 = self.bbox(label) or (0, 0, 0, 0)
        d = int(o["diameter"]) or max(x2 - x1, y2 - y1) + 2 * int(o["padx"])
        super().configure(width=d, height=d)

        w, h = self.winfo_width(), self.winfo_height()
        cx = w / 2 if w > 1 else d / 2
        cy = h / 2 if h > 1 else d / 2
        self._circle = (cx, cy, d / 2)

        bw = int(o["borderwidth"])
        r = d / 2 - max(bw, 2)
        pressed = self._pressed and self._hover
        self.create_oval(cx - r, cy - r, cx + r, cy + r, fill=fill,
                         outline=o["outline"] if bw else fill,
                         width=bw + 1 if pressed else bw)
        if self.focus_get() == self:
            self.create_oval(cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4,
                             outline=color, dash=(2, 3))

        shift = 1 if pressed else 0
        self.coords(label, cx + shift, cy + shift)
        self.tag_raise(label)

    def _inside(self, event):
        cx, cy, r = self._circle
        return (event.x - cx) ** 2 + (event.y - cy) ** 2 <= r ** 2

    def _on_motion(self, event):
        inside = self._inside(event)
        if inside != self._hover:
            self._hover = inside
            self._redraw()

    def _on_leave(self, event):
        self._hover = False
        self._redraw()

    def _on_press(self, event):
        if self._opts["state"] != "disabled" and self._inside(event):
            self._pressed = self._hover = True
            self._redraw()

    def _on_release(self, event):
        clicked = self._pressed and self._inside(event)
        self._pressed = False
        self._redraw()
        if clicked:
            self.invoke()

    def _on_space(self, event):
        self.invoke()

    def _on_redraw(self, event):
        self._redraw()



if __name__ == "__main__":
    root = tk.Tk()
    root.title("Круглая кнопка")
    root.geometry("300x300")

    count = tk.IntVar(value=0)

    def click():
        count.set(count.get() + 1)

    tk.Label(root, textvariable=count, font=("Arial", 20)).pack(pady=10)

    btn = RoundButton(root, text="Жми", command=click,
                      diameter=100, bg="#4a90d9", fg="white",
                      activebackground="#357abd", activeforeground="white",
                      font=("Arial", 14, "bold"))
    btn.pack(pady=10)

    def toggle():
        btn["state"] = "disabled" if btn["state"] == "normal" else "normal"

    RoundButton(root, text="Вкл/Выкл", command=toggle).pack()

    root.mainloop()