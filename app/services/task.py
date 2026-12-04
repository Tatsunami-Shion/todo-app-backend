from sqlalchemy.orm import Session

from app.cache.redis import RedisCacheBackend
from app.core.config import get_settings
from app.repositories.task import TaskRepository
from app.schemas.task import TaskCreateSchema, TaskReadSchema, TaskUpdateSchema


settings = get_settings()


class TaskNotFound(Exception):
    """Задача не найдена"""

class TaskService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.task_repository = TaskRepository(db)
        self.cache = RedisCacheBackend(redis_url=settings.redis_url, cache_ttl_seconds=settings.cache_ttl_seconds)
    
    def list_tasks(self) -> list[TaskReadSchema]:
        cached_tasks = self.cache.get(settings.cache_tasks_key)
        if cached_tasks is not None:
            return cached_tasks
            
        tasks_orm = self.task_repository.get_all()
        
        task_read = [TaskReadSchema.model_validate(task) for task in tasks_orm]
        tasks_for_cache = [task.model_dump() for task in task_read]
        self.cache.set(settings.cache_tasks_key, tasks_for_cache)
        
        return task_read
    
    def create_task(self, task_create: TaskCreateSchema) -> TaskReadSchema:
        self.cache.delete(settings.cache_tasks_key)
        
        task_orm = self.task_repository.create(title=task_create.title)
        self.db.commit()
        return TaskReadSchema.model_validate(task_orm)
        
    def update_task(self, task_id: str, task_update: TaskUpdateSchema) -> TaskReadSchema:
        self.cache.delete(settings.cache_tasks_key)
        
        task_for_update = self.task_repository.get_by_id(task_id=task_id)
        if not task_for_update:
            raise TaskNotFound("Задача не найдена")
        if task_update.title is not None:
            task_for_update.title = task_update.title
        if task_update.completed is not None:
            task_for_update.completed = task_update.completed
         
        self.db.commit()   
        return TaskReadSchema.model_validate(task_for_update)
    def delete_task(self, task_id: str) -> None:
        self.cache.delete(settings.cache_tasks_key)
        
        task_for_delete = self.task_repository.get_by_id(task_id=task_id)
        if not task_for_delete:
            raise TaskNotFound("Задача не найдена")
        self.task_repository.delete(task_for_delete)
        self.db.commit()