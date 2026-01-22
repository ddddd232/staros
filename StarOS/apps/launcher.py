# apps/launcher.py
import tkinter as tk
from apps.terminal import run_terminal_gui
from kernel import commands

def run_launcher_gui(root, state, user=None):
    win = tk.Toplevel(root)
    win.title("Launcher")
    win.geometry("400x300")
    win.configure(bg="#111")

    label = tk.Label(win, text="StarOS Launcher", bg="#111", fg="purple", font=("Consolas", 20))
    label.pack(pady=20)

    # Terminal button
    btn_terminal = tk.Button(
        win,
        text="Terminal",
        width=20,
        command=lambda: run_terminal_gui(root, state, command_callback=commands.execute, user=user)
    )
    btn_terminal.pack(pady=10)

    # Exit launcher button
    btn_exit = tk.Button(win, text="Exit Launcher", width=20, command=win.destroy)
    btn_exit.pack(pady=10)

    win.focus()
    win.grab_set()
