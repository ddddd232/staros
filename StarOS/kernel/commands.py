def execute(command, state):
    args = command.strip().split()
    if not args:
        return ""
    cmd = args[0]

    if cmd == "help":
        return "Commands: help, apps, terminal, ps, exit"
    elif cmd == "apps":
        # Instead of calling GUI here, just signal it
        return "LAUNCH_APPS"
    elif cmd == "terminal":
        # Signal to GUI to open terminal
        return "LAUNCH_TERMINAL"
    elif cmd == "ps":
        return "Processes:\n" + "\n".join(state.processes)
    elif cmd == "exit":
        state.running = False
        return "Shutting down..."
    else:
        return f"Unknown command: {cmd}"
