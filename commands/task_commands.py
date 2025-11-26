class Command:
    def execute(self):
        pass

class CreateTaskCommand(Command):
    def __init__(self, receiver, task):
        self.receiver = receiver
        self.task = task
    def execute(self):
        return self.receiver.create(self.task)

class UpdateTaskCommand(Command):
    def __init__(self, receiver, task_id, updates):
        self.receiver = receiver
        self.task_id = task_id
        self.updates = updates
    def execute(self):
        return self.receiver.update(self.task_id, self.updates)

class DeleteTaskCommand(Command):
    def __init__(self, receiver, task_id):
        self.receiver = receiver
        self.task_id = task_id
    def execute(self):
        return self.receiver.delete(self.task_id)

class ListTasksCommand(Command):
    def __init__(self, receiver):
        self.receiver = receiver
    def execute(self):
        return self.receiver.list()
