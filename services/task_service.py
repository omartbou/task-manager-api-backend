from repository.task_repository import TaskRepository
from schemas.task import TaskCreate


class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def create(self, task_data: TaskCreate, user_id: int):
        return self.repo.create(task_data.title,task_data.description, user_id)

    def get_tasks(self, user_id: int, is_admin: bool):
        return self.repo.get_all(user_id=user_id, is_admin=is_admin)

    def update(self, task_id, title):
        return self.repo.update(task_id,title)
    def delete(self, task_id):
        return self.repo.delete_task(task_id)