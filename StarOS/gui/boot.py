import tkinter as tk
import time

def boot_screen():
    win = tk.Toplevel()
    win.configure(bg="black")
    win.overrideredirect(True)
    win.geometry("500x300+500+300")
    label = tk.Label(win, text="★ StarOS ★", fg="purple", bg="black", font=("Consolas", 28))
    label.pack(expand=True)
    win.update()
    time.sleep(2)
    win.destroy()
