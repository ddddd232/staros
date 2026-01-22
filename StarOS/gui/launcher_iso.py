# gui/launcher_iso.py
import tkinter as tk
from apps.launcher import run_launcher_gui
from kernel.users import login

def iso_launcher(root, state):
    win = tk.Toplevel(root)
    win.title("StarOS ISO Launcher")
    win.geometry("600x400")
    win.configure(bg="black")

    label = tk.Label(win, text="★ StarOS Boot Menu ★", fg="purple", bg="black", font=("Consolas", 28))
    label.pack(pady=20)

    tk.Label(win, text="Username:", bg="black", fg="white").pack()
    entry_user = tk.Entry(win)
    entry_user.pack()

    tk.Label(win, text="Password:", bg="black", fg="white").pack()
    entry_pass = tk.Entry(win, show="*")
    entry_pass.pack()

    msg_label = tk.Label(win, text="", bg="black", fg="red")
    msg_label.pack(pady=10)

    def login_click():
        username = entry_user.get()
        password = entry_pass.get()
        if login(username, password):
            msg_label.config(text="Login successful!", fg="green")
            win.after(500, lambda: [win.destroy(), run_launcher_gui(root, state, user=username)])
        else:
            msg_label.config(text="Invalid username/password", fg="red")

    btn_login = tk.Button(win, text="Login", command=login_click)
    btn_login.pack(pady=10)

    btn_exit = tk.Button(win, text="Exit", command=root.destroy)
    btn_exit.pack(pady=10)
