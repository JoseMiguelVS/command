class TaskInvoker:
    def __init__(self):
        self.history = []

    def run(self, command):
        self.history.append(command)
        return command.execute()
