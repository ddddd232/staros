class SystemState:
    def __init__(self):
        self.processes = []
        self.plugins = []
        self.running = True

    def add_process(self, name):
        self.processes.append(name)

    def remove_process(self, name):
        if name in self.processes:
            self.processes.remove(name)
