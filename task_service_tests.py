from task_service import TaskService

class TaskServiceTests:

    def run_tests(self):
        service = TaskService()
        service.add_task("Create repository")
        service.add_task("Push code to Git")

        print("Test result:")
        service.show_tasks()

if __name__ == "__main__":
    tests = TaskServiceTests()
    tests.run_tests()