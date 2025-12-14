from itask_service import ITaskService

class TaskService(ITaskService):

    def __init__(self):
        self.tasks = []

    def add_task(self, task: str):
        self.tasks.append(task)

    def show_tasks(self):
        for task in self.tasks:
            print(f"- {task}")
