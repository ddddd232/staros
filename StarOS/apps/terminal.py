import tkinter as tk
from kernel import commands

ASCII_BANNER = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⢄⣴⣾⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣤⣤⣤⣀⣀⣀⣀⣀⣀⣀⣶⡷⠋⣸⣾⣥⣤⣤⣤⣤⣤⣤⣤⣤⣤⡤
⠀⠀⠀⠀⠀⠀⠘⢿⣿⣿⡛⠛⠛⠛⠛⠛⠋⠀⠀⠛⠛⠛⠛⠛⠛⣻⣿⡿⠿⠛⠋⠁
⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣶⠶⠟⠋⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⠟⠃⠀⠀⠀⠀⣰⣤⠾⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣠⣾⠟⠁⣀⣴⣴⣆⠀⢀⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⣾⣟⣥⣶⡿⠟⠛⢷⣿⣷⣾⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⣠⣿⣿⡿⠟⠋⠀⠀⠀⠀⠀⠻⣿⣾⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⣠⠾⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

def run_terminal_gui(root, state, command_callback=None, user=None):
    win = tk.Toplevel(root)
    win.title("StarOS kernel")
    win.geometry("600x400")
    
    # Colors
    bg_color = "black"          # Black background for banner visibility
    fg_color = "#7b00ff"        # Light purple text for prompt/commands
    banner_color = "#7b00ff"    # Banner color (light purple)

    text = tk.Text(win, bg=bg_color, fg=fg_color, insertbackground=fg_color)
    text.pack(expand=True, fill="both")

    # Insert ASCII banner in purple
    text.insert("end", ASCII_BANNER + "\n", "banner")
    text.tag_config("banner", foreground=banner_color)

    # Mark the end of the banner so user can't delete it
    text.mark_set("banner_end", "insert")

    # Insert initial prompt
    prompt = f"[{user if user else 'guest'}@StarOS]> "
    text.insert("end", prompt)
    text.mark_set("input_start", "insert")
    text.focus()

    # Command history
    history = []
    history_index = [0]

    def on_key(event):
        banner_index = text.index("banner_end")
        input_index = text.index("input_start")

        # Prevent cursor moving above banner
        if text.index("insert") < banner_index:
            text.mark_set("insert", input_index)

        # Prevent deleting the prompt/banner
        if event.keysym == "BackSpace":
            if text.index("insert") <= input_index:
                return "break"

        # Handle Enter
        elif event.keysym == "Return":
            cmd = text.get(input_index, "end-1c").strip()
            text.insert("end", "\n")

            if cmd:
                history.append(cmd)
                history_index[0] = len(history)

            if command_callback:
                result = command_callback(cmd, state)
                if result == "LAUNCH_TERMINAL":
                    text.insert("end", "[Terminal already open]\n")
                elif result == "LAUNCH_APPS":
                    text.insert("end", "[Apps menu would open]\n")
                elif result:
                    text.insert("end", str(result) + "\n")

            # Insert new prompt
            text.insert("end", prompt)
            text.mark_set("input_start", "insert")
            text.see("end")
            return "break"

        # Prevent moving cursor before prompt
        elif event.keysym in ["Left", "Home", "Up", "Down"]:
            if text.index("insert") <= input_index:
                return "break"

    text.bind("<Key>", on_key)
