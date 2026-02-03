from fastapi import Depends
from sqlalchemy.orm import Session
from .database import get_db
from .repositories.todo_repository import TodoRepository
from .services.todo_service import TodoService


def get_todo_repository(db: Session = Depends(get_db)) -> TodoRepository:
    """
    TodoRepository のファクトリー関数

    データベースセッションを注入してTodoRepositoryインスタンスを作成
    """
    return TodoRepository(db)


def get_todo_service(
    repository: TodoRepository = Depends(get_todo_repository)
) -> TodoService:
    """
    TodoService のファクトリー関数

    TodoRepositoryを注入してTodoServiceインスタンスを作成
    """
    return TodoService(repository)
