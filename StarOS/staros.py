from gui.boot import boot_screen
from gui.launcher_iso import iso_launcher
from kernel.state import SystemState
from services.plugins import load_plugins
from services.network import start_server
import tkinter as tk

def main():
    # Create the main Tk root
    root = tk.Tk()
    root.withdraw()  # hide while booting

    # Boot screen
    boot_screen()

    # OS state
    state = SystemState()

    # Load plugins
    load_plugins(state)

    # Start network shell in background
    start_server()

    # Launch ISO menu
    iso_launcher(root, state)

    # Run mainloop
    root.mainloop()

if __name__ == "__main__":
    main()
