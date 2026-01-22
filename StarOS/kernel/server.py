from kernel.commands import execute

class KernelServer:
    def __init__(self, state):
        self.state = state

    def start(self):
        print("StarOS Kernel started.")
        while self.state.running:
            try:
                cmd = input("StarOS> ")
                execute(cmd, self.state)
            except KeyboardInterrupt:
                print("\nUse 'exit' to shut down.")
