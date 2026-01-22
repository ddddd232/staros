import tkinter as tk
from datetime import datetime
import time

# ----- Main Window -----
root = tk.Tk()
root.title("StarOS")
root.geometry("1280x720")
root.configure(bg="#6495ED")  # Desktop background color

# ----- Taskbar -----
taskbar = tk.Frame(root, bg="#282828", height=40)
taskbar.pack(side="bottom", fill="x")

# ----- Clock -----
clock_label = tk.Label(taskbar, bg="#282828", fg="white", font=("Segoe UI", 12))
clock_label.pack(side="right", padx=10)

def update_clock():
    clock_label.config(text=datetime.now().strftime("%H:%M:%S"))
    root.after(1000, update_clock)

update_clock()

# ----- Start Menu -----
start_menu = tk.Frame(root, bg="#383838", width=300, height=300)
start_menu.place_forget()  # Hidden by default

tk.Label(start_menu, text="StarOS Apps", bg="#383838", fg="white", font=("Segoe UI", 16)).pack(pady=10)

# ----- Draggable Window Class -----
class DraggableWindow(tk.Toplevel):
    def __init__(self, title, width=400, height=300):
        super().__init__(root)
        self.title(title)
        self.geometry(f"{width}x{height}+200+100")
        self.overrideredirect(True)  # Remove default window border
        self.configure(bg="#FFFFFF")
        
        # Header for dragging
        self.header = tk.Frame(self, bg="#0078D7", height=30)
        self.header.pack(fill="x")
        self.header.bind("<Button-1>", self.start_move)
        self.header.bind("<B1-Motion>", self.do_move)
        
        tk.Label(self.header, text=title, bg="#0078D7", fg="white").pack(side="left", padx=5)
        tk.Button(self.header, text="X", bg="#FF5F56", fg="white", command=self.destroy).pack(side="right", padx=5)
        
        # Content frame
        self.content = tk.Frame(self, bg="#FFFFFF")
        self.content.pack(expand=True, fill="both")
    
    def start_move(self, event):
        self.x = event.x
        self.y = event.y
    
    def do_move(self, event):
        dx = event.x - self.x
        dy = event.y - self.y
        x = self.winfo_x() + dx
        y = self.winfo_y() + dy
        self.geometry(f"+{x}+{y}")

# ----- App Functions -----
def open_terminal():
    win = DraggableWindow("Terminal")
    tk.Label(win.content, text="Terminal placeholder", bg="white").pack(padx=10, pady=10)

def open_text_editor():
    win = DraggableWindow("Text Editor")
    tk.Text(win.content, height=10, width=40).pack(padx=10, pady=10)

def open_settings():
    win = DraggableWindow("Settings")
    tk.Label(win.content, text="Settings placeholder", bg="white").pack(padx=10, pady=10)

# ----- Start Menu Buttons -----
tk.Button(start_menu, text="Terminal", width=20, command=open_terminal).pack(pady=5)
tk.Button(start_menu, text="Text Editor", width=20, command=open_text_editor).pack(pady=5)
tk.Button(start_menu, text="Settings", width=20, command=open_settings).pack(pady=5)

# ----- Start Button -----
def toggle_start_menu():
    if start_menu.winfo_ismapped():
        start_menu.place_forget()
    else:
        start_menu.place(x=0, y=root.winfo_height()-300)

start_button = tk.Button(taskbar, text="Start", bg="#0078D7", fg="white", font=("Segoe UI", 12),
                         command=toggle_start_menu)
start_button.pack(side="left", padx=5, pady=2)

# ----- Main Loop -----
root.mainloop()
