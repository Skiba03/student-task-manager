from abc import ABC, abstractmethod

class ITaskService(ABC):

    @abstractmethod
    def add_task(self, task: str):
        pass

    @abstractmethod
    def show_tasks(self):
        pass