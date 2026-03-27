from sqlalchemy.orm import Session

from models.task import Task


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, title: str, description: str, user_id: int) -> Task:
        task = Task(title=title, description=description, user_id=user_id)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_all(self, user_id: int = None, is_admin: bool = False):
        query = self.db.query(Task)
        if not is_admin:
            query = query.filter(Task.user_id == user_id)
        return query.all()

    def get_task_by_id(self, task_id: int):
        return self.db.query(Task).filter(Task.id == task_id).first()

    def update(self, task_id: int, task_data) -> Task:
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if task:
            task.title = task_data.title
            task.description = task_data.description
            task.completed = task_data.completed
            self.db.commit()
            self.db.refresh(task)
        return task

    def delete_task(self, task_id: int):
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if task :
            self.db.delete(task)
            self.db.commit()
        return task